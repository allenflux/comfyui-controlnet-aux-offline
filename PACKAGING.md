# Packaging & Hardening Summary — `comfyui-controlnet-aux-offline`

| Field | Value |
| --- | --- |
| Package Name | `comfyui-controlnet-aux-offline` |
| Version | `1.1.7` |
| PublisherId | `thirdparty` |
| Upstream Source | `https://github.com/Fannovel16/comfyui_controlnet_aux` (`unknown`) |
| Python Files Modified | `43` / `667` |
| OOM Preflight Call Sites Guarded | `13` |
| HuggingFace Calls Hardened (`local_files_only=True`) | `60` |
| Runtime `pip` Calls Neutralized | `0` |
| `torch.cuda.empty_cache()` Guarded | `9` |
| Top-Level `PromptServer.instance` Guarded | `0` |
| Remote Web Assets Localized | `all local / no remote runtime assets` |
| Built-in Offline Fallbacks | `none required` |
| Non-Runtime Bloat / Cache Files Stripped | `1` |
| Syntax Check (`compile` all `.py`) | **PASS** (`0` compiled, `0` pre-existing upstream non-Py3 skipped) |
| Public Safety Scan | **PASS** (0 internal paths/domains/tokens) |
| Live ComfyUI Acceptance | Deferred to batch real-GPU-host verification |
