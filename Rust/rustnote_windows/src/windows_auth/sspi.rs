//! Windows の SSPI（認証の仕組みを呼び出す窓口）を、Rust から安全に使うための包み。
//!
//! SSPI は C 言語の関数なので、Rust から呼ぶには `unsafe`（コンパイラーが安全を確かめられない
//! 部分）が要る。`unsafe` はこのファイルの中だけに閉じ込め、外には安全な関数だけを見せる。
//!
//! - `ServerCredentials` … サーバーとして認証を受け付けるための「資格」。起動のときに 1 回だけ作る
//! - `ServerContext`     … 1 人の利用者との認証のやり取り（何往復か続く）を覚えておく入れ物
//! - `ClientContext`     … 利用者の側の役（テストと動作確認のコマンドで使う）

use std::ffi::c_void;
use std::fmt;
use std::ptr;

use windows_sys::Win32::Foundation::{
    CloseHandle, HANDLE, SEC_E_OK, SEC_I_COMPLETE_AND_CONTINUE, SEC_I_COMPLETE_NEEDED,
    SEC_I_CONTINUE_NEEDED,
};
use windows_sys::Win32::Security::Authentication::Identity::{
    ASC_REQ_ALLOCATE_MEMORY, ASC_REQ_CONNECTION, AcceptSecurityContext, AcquireCredentialsHandleW,
    DeleteSecurityContext, FreeContextBuffer, FreeCredentialsHandle, ISC_REQ_ALLOCATE_MEMORY,
    ISC_REQ_CONNECTION, InitializeSecurityContextW, NEGOSSP_NAME_W, QueryContextAttributesW,
    QuerySecurityContextToken, SECBUFFER_TOKEN, SECBUFFER_VERSION, SECPKG_ATTR_NAMES,
    SECPKG_CRED_INBOUND, SECPKG_CRED_OUTBOUND, SECURITY_NATIVE_DREP, SecBuffer, SecBufferDesc,
    SecPkgContext_NamesW,
};
use windows_sys::Win32::Security::Credentials::SecHandle;
use windows_sys::Win32::Security::{CheckTokenMembership, LookupAccountNameW};

/// SSPI の関数が返した失敗の番号（HRESULT。例: 0x8009030C はログインの失敗）
#[derive(Clone, Copy, PartialEq, Eq)]
pub struct SspiError {
    pub function: &'static str,
    pub code: i32,
}

impl SspiError {
    /// よく出る番号に、日本語の説明を付ける
    pub fn meaning(&self) -> &'static str {
        match self.code as u32 {
            0x8009_030C => "ログインに失敗しました（SEC_E_LOGON_DENIED）",
            0x8009_0308 => "認証のデータが壊れているか、順番が違います（SEC_E_INVALID_TOKEN）",
            0x8009_0311 => "認証を確かめる相手（ドメインコントローラー）に届きません（SEC_E_NO_AUTHENTICATING_AUTHORITY）",
            0x8009_0322 => "サーバーの名前（SPN）が違います（SEC_E_WRONG_PRINCIPAL）",
            0x8009_0324 => "サーバーと PC の時計がずれています（SEC_E_TIME_SKEW）",
            0x8009_0305 => "Negotiate の仕組みが見つかりません（SEC_E_SECPKG_NOT_FOUND）",
            0x8009_030E => "名乗るための資格情報がありません（SEC_E_NO_CREDENTIALS）",
            0x8007_0534 => "その名前のアカウントやグループが見つかりません（ERROR_NONE_MAPPED）",
            _ => "Windows の認証の関数が失敗しました",
        }
    }
}

impl fmt::Debug for SspiError {
    fn fmt(&self, f: &mut fmt::Formatter<'_>) -> fmt::Result {
        write!(f, "{} が 0x{:08X} を返しました", self.function, self.code as u32)
    }
}

impl fmt::Display for SspiError {
    fn fmt(&self, f: &mut fmt::Formatter<'_>) -> fmt::Result {
        write!(f, "{}（{} が 0x{:08X} を返しました）", self.meaning(), self.function, self.code as u32)
    }
}

impl std::error::Error for SspiError {}

/// 1 往復の結果
#[derive(Debug)]
pub enum Step {
    /// まだ続きがある。この値をブラウザに送り、もう 1 往復してもらう
    Continue(Vec<u8>),
    /// 認証が終わった。最後にブラウザへ送る値（空のこともある）
    Done(Vec<u8>),
}

/// 資格（Negotiate の受け付け役）。作るのに少し時間がかかるので、起動のときに 1 回だけ作る
pub struct ServerCredentials(SecHandle);

// SecHandle は 2 つの数（Windows の中の番号）なので、スレッドをまたいで使ってよい。
// SSPI の資格は、いくつものスレッドから同時に使ってよいと決められている
unsafe impl Send for ServerCredentials {}
unsafe impl Sync for ServerCredentials {}

impl ServerCredentials {
    pub fn acquire() -> Result<ServerCredentials, SspiError> {
        acquire(SECPKG_CRED_INBOUND).map(ServerCredentials)
    }
}

impl Drop for ServerCredentials {
    fn drop(&mut self) {
        // SAFETY: acquire で作った資格を、ここで 1 回だけ片付ける
        unsafe { FreeCredentialsHandle(&self.0) };
    }
}

/// 1 人の利用者との認証のやり取り
#[derive(Default)]
pub struct ServerContext {
    handle: Option<SecHandle>,
}

// 1 つのやり取りは、同時には 1 つのスレッドからしか使わない（Mutex の中か、持ち主が 1 人）
unsafe impl Send for ServerContext {}

impl ServerContext {
    /// ブラウザから届いた値を SSPI に渡して、1 往復進める
    pub fn accept(&mut self, credentials: &ServerCredentials, input: &[u8]) -> Result<Step, SspiError> {
        let mut input_buffer = token_buffer(input);
        let input_desc = buffer_desc(&mut input_buffer);
        let mut output_buffer = token_buffer(&[]);
        let mut output_desc = buffer_desc(&mut output_buffer);
        // 1 回目は新しいやり取りを作り、2 回目からは前のやり取りの続きにする
        let mut handle = self.handle.unwrap_or_default();
        let previous: *const SecHandle = match &self.handle {
            Some(h) => h,
            None => ptr::null(),
        };
        let mut attributes = 0u32;
        let mut expiry = 0i64;
        // SAFETY: どのポインターも、この関数の中で生きている変数を指している。
        // ASC_REQ_ALLOCATE_MEMORY を付けたので、返す値の置き場所は SSPI が用意する（後で take_buffer が片付ける）
        let status = unsafe {
            AcceptSecurityContext(
                &credentials.0,
                previous,
                &input_desc,
                ASC_REQ_ALLOCATE_MEMORY | ASC_REQ_CONNECTION,
                SECURITY_NATIVE_DREP,
                &mut handle,
                &mut output_desc,
                &mut attributes,
                &mut expiry,
            )
        };
        let output = take_buffer(&output_buffer);
        step_result("AcceptSecurityContext", status, &mut self.handle, handle, output)
    }

    /// 認証が終わった利用者の名前（例: `CORP\taro.yamada`）
    pub fn user_name(&self) -> Result<String, SspiError> {
        let handle = self.finished_handle("QueryContextAttributesW")?;
        let mut names = SecPkgContext_NamesW {
            sUserName: ptr::null_mut(),
        };
        // SAFETY: names は SECPKG_ATTR_NAMES のときに決められた形の入れ物
        let status = unsafe {
            QueryContextAttributesW(
                &handle,
                SECPKG_ATTR_NAMES,
                (&mut names as *mut SecPkgContext_NamesW).cast::<c_void>(),
            )
        };
        if status != SEC_E_OK {
            return Err(SspiError { function: "QueryContextAttributesW", code: status });
        }
        // SAFETY: sUserName は 0 で終わる UTF-16 の文字列。読んだら FreeContextBuffer で返す
        let name = unsafe {
            let text = utf16_until_nul(names.sUserName);
            FreeContextBuffer(names.sUserName.cast::<c_void>());
            text
        };
        Ok(name)
    }

    /// 認証が終わった利用者が、Windows のグループ（例: `CORP\RustNote-Users`）に入っているか
    pub fn is_member_of(&self, sid: &Sid) -> Result<bool, SspiError> {
        let handle = self.finished_handle("QuerySecurityContextToken")?;
        let mut token: HANDLE = ptr::null_mut();
        // SAFETY: 利用者の「通行証」（アクセストークン）を受け取る。使い終わったら CloseHandle で返す
        let status = unsafe { QuerySecurityContextToken(&handle, &mut token) };
        if status != SEC_E_OK {
            return Err(SspiError { function: "QuerySecurityContextToken", code: status });
        }
        let mut is_member = 0;
        // SAFETY: token と sid は、ここまでで正しく作った物
        let ok = unsafe { CheckTokenMembership(token, sid.0.as_ptr().cast_mut().cast(), &mut is_member) };
        let error = last_error();
        // SAFETY: QuerySecurityContextToken で受け取った通行証を返す
        unsafe { CloseHandle(token) };
        if ok == 0 {
            return Err(SspiError { function: "CheckTokenMembership", code: error });
        }
        Ok(is_member != 0)
    }

    fn finished_handle(&self, function: &'static str) -> Result<SecHandle, SspiError> {
        // 0x80090301 = SEC_E_INVALID_HANDLE（まだ認証が始まっていない）
        self.handle.ok_or(SspiError { function, code: 0x8009_0301_u32 as i32 })
    }
}

impl Drop for ServerContext {
    fn drop(&mut self) {
        if let Some(handle) = &self.handle {
            // SAFETY: accept で作ったやり取りを、ここで 1 回だけ片付ける
            unsafe { DeleteSecurityContext(handle) };
        }
    }
}

/// 利用者の側の役。今 Windows にログインしている人として、サーバーに名乗る。
/// （ブラウザが中でしていることと同じ。テストと `rustnote.exe selftest` で使う）
pub struct ClientContext {
    credentials: SecHandle,
    handle: Option<SecHandle>,
    target: Vec<u16>,
}

unsafe impl Send for ClientContext {}

impl ClientContext {
    /// target はサーバーの名前（SPN）。例: `HTTP/rustnote.corp.example`
    pub fn new(target: &str) -> Result<ClientContext, SspiError> {
        Ok(ClientContext {
            credentials: acquire(SECPKG_CRED_OUTBOUND)?,
            handle: None,
            target: target.encode_utf16().chain(Some(0)).collect(),
        })
    }

    /// サーバーから届いた値（1 回目は空）を渡して、サーバーへ送る値を作る
    pub fn initialize(&mut self, input: &[u8]) -> Result<Step, SspiError> {
        let mut input_buffer = token_buffer(input);
        let input_desc = buffer_desc(&mut input_buffer);
        let mut output_buffer = token_buffer(&[]);
        let mut output_desc = buffer_desc(&mut output_buffer);
        let mut handle = self.handle.unwrap_or_default();
        let previous: *const SecHandle = match &self.handle {
            Some(h) => h,
            None => ptr::null(),
        };
        let mut attributes = 0u32;
        let mut expiry = 0i64;
        // SAFETY: accept と同じ。1 回目は受け取った値が無いので、入力に空（null）を渡す
        let status = unsafe {
            InitializeSecurityContextW(
                &self.credentials,
                previous,
                self.target.as_ptr(),
                ISC_REQ_ALLOCATE_MEMORY | ISC_REQ_CONNECTION,
                0,
                SECURITY_NATIVE_DREP,
                if input.is_empty() { ptr::null() } else { &input_desc },
                0,
                &mut handle,
                &mut output_desc,
                &mut attributes,
                &mut expiry,
            )
        };
        let output = take_buffer(&output_buffer);
        step_result("InitializeSecurityContextW", status, &mut self.handle, handle, output)
    }
}

impl Drop for ClientContext {
    fn drop(&mut self) {
        // SAFETY: new と initialize で作った物を、ここで 1 回だけ片付ける
        unsafe {
            if let Some(handle) = &self.handle {
                DeleteSecurityContext(handle);
            }
            FreeCredentialsHandle(&self.credentials);
        }
    }
}

// ---------------------------------------------------------------------------
// 中で使う小さな関数
// ---------------------------------------------------------------------------

fn acquire(usage: u32) -> Result<SecHandle, SspiError> {
    let mut handle = SecHandle::default();
    let mut expiry = 0i64;
    // SAFETY: 名前（principal）を null にすると「今このプログラムを動かしているアカウント」になる
    let status = unsafe {
        AcquireCredentialsHandleW(
            ptr::null(),
            NEGOSSP_NAME_W,
            usage,
            ptr::null(),
            ptr::null(),
            None,
            ptr::null(),
            &mut handle,
            &mut expiry,
        )
    };
    if status != SEC_E_OK {
        return Err(SspiError { function: "AcquireCredentialsHandleW", code: status });
    }
    Ok(handle)
}

fn step_result(
    function: &'static str,
    status: i32,
    slot: &mut Option<SecHandle>,
    handle: SecHandle,
    output: Vec<u8>,
) -> Result<Step, SspiError> {
    match status {
        SEC_E_OK => {
            *slot = Some(handle);
            Ok(Step::Done(output))
        }
        SEC_I_CONTINUE_NEEDED => {
            *slot = Some(handle);
            Ok(Step::Continue(output))
        }
        // CompleteAuthToken が要る、という返事は Negotiate では来ない。来たら失敗として扱う
        SEC_I_COMPLETE_NEEDED | SEC_I_COMPLETE_AND_CONTINUE => Err(SspiError { function, code: status }),
        _ => Err(SspiError { function, code: status }),
    }
}

/// SSPI に渡す「値の入れ物」（SecBuffer）を作る
fn token_buffer(bytes: &[u8]) -> SecBuffer {
    SecBuffer {
        cbBuffer: bytes.len() as u32,
        BufferType: SECBUFFER_TOKEN,
        pvBuffer: if bytes.is_empty() { ptr::null_mut() } else { bytes.as_ptr().cast_mut().cast() },
    }
}

/// 入れ物 1 つをまとめる表（SecBufferDesc）を作る
fn buffer_desc(buffer: &mut SecBuffer) -> SecBufferDesc {
    SecBufferDesc {
        ulVersion: SECBUFFER_VERSION,
        cBuffers: 1,
        pBuffers: buffer,
    }
}

/// SSPI が用意した入れ物の中身を Vec<u8> に写し、入れ物を SSPI に返す
fn take_buffer(buffer: &SecBuffer) -> Vec<u8> {
    if buffer.pvBuffer.is_null() {
        return Vec::new();
    }
    // SAFETY: pvBuffer は SSPI が用意した cbBuffer バイトの場所。写したら FreeContextBuffer で返す
    unsafe {
        let bytes = std::slice::from_raw_parts(buffer.pvBuffer.cast::<u8>(), buffer.cbBuffer as usize).to_vec();
        FreeContextBuffer(buffer.pvBuffer);
        bytes
    }
}

/// 0 で終わる UTF-16 の文字列を String にする
///
/// # Safety
/// p は、0 で終わる UTF-16 の文字列を指していること
unsafe fn utf16_until_nul(p: *const u16) -> String {
    if p.is_null() {
        return String::new();
    }
    let mut len = 0;
    // SAFETY: 呼ぶ側が「0 で終わる」ことを約束している
    unsafe {
        while *p.add(len) != 0 {
            len += 1;
        }
        String::from_utf16_lossy(std::slice::from_raw_parts(p, len))
    }
}

/// SID（Windows がアカウントやグループを見分ける番号）。中身はバイトの並び
#[derive(Clone, Debug, PartialEq, Eq)]
pub struct Sid(Vec<u8>);

/// グループの名前から SID を探す。名前が見つからないときは
/// 0x80070534（ERROR_NONE_MAPPED: 名前に当たるアカウントがありません）が返る
pub fn lookup_sid(name: &str) -> Result<Sid, SspiError> {
    let wide: Vec<u16> = name.encode_utf16().chain(Some(0)).collect();
    let mut sid = vec![0u8; 256];
    let mut sid_len = sid.len() as u32;
    let mut domain = vec![0u16; 256];
    let mut domain_len = domain.len() as u32;
    let mut kind = 0;
    // SAFETY: 入れ物の大きさ（256）を正しく渡している。足りなければ失敗が返る
    let ok = unsafe {
        LookupAccountNameW(
            ptr::null(),
            wide.as_ptr(),
            sid.as_mut_ptr().cast(),
            &mut sid_len,
            domain.as_mut_ptr(),
            &mut domain_len,
            &mut kind,
        )
    };
    if ok == 0 {
        return Err(SspiError { function: "LookupAccountNameW", code: last_error() });
    }
    sid.truncate(sid_len as usize);
    Ok(Sid(sid))
}

/// 直前の Windows の関数の失敗の番号（GetLastError）を HRESULT の形にする
fn last_error() -> i32 {
    let code = std::io::Error::last_os_error().raw_os_error().unwrap_or(0);
    // HRESULT_FROM_WIN32: 0x8007xxxx の形
    if code <= 0 { code } else { ((code as u32 & 0xFFFF) | 0x8007_0000) as i32 }
}

#[cfg(test)]
mod tests {
    use super::*;

    /// よく出る失敗には、番号の名前と日本語の説明が付く
    #[test]
    fn common_codes_have_japanese_meanings() {
        let no_credentials = SspiError {
            function: "InitializeSecurityContextW",
            code: 0x8009_030E_u32 as i32,
        };
        let text = no_credentials.to_string();
        assert!(text.contains("SEC_E_NO_CREDENTIALS"), "{text}");
        assert!(text.contains("0x8009030E"), "{text}");
    }
}
