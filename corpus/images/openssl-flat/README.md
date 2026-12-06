# Image evidence fixture

A flattened container image layer with an OpenSSL package.

| File | Purpose |
|------|---------|
| `var/lib/dpkg/status` | Package record for `libssl3` 3.0.13 |
| `var/lib/dpkg/info/libssl3:amd64.list` | Owns the library |
| `usr/lib/x86_64-linux-gnu/libssl.so.3` | Minimal ELF shared object |

A scanner that only reads source scores zero here. A container-aware scanner reports the OpenSSL build and its version.
