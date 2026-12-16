#![cfg_attr(not(debug_assertions), windows_subsystem = "windows")]
fn main() {
    tauri::Builder::default()
        .on_page_load(|_, payload| {
            if matches!(payload.event(), tauri::webview::PageLoadEvent::Finished)
                && (payload.url().scheme() == "tauri" || payload.url().host_str() == Some("tauri.localhost"))
            {
                eprintln!("SPEC_DESKTOP_LOCAL_PAGE_LOADED");
            }
        })
        .run(tauri::generate_context!())
        .expect("SPEC Studio desktop runtime failed");
}
