# scripts/

| Script | Runs on | Purpose |
|---|---|---|
| `create-lxc.sh` | Proxmox host | Create the container and install learnbox |
| `update-lxc.sh` | Proxmox host | Update it in place |
| `install.sh`, `update.sh` | Inside the container | Toolchains, build, systemd services |
| `setup-oci.sh` | Cloud VM | Public hostname behind Cloudflare Access |
| `smoke.sh`, `ci-smoke.sh` | Anywhere / CI | Health check after install or update |
| `import-python-tutorial.py`, `tutorial_words.py` | Dev PC | Imports the official Python tutorial; adds its word lists from `python-tutorial-words/` |
| `make-lofi-bed.py` | Dev PC | Generates the background music bed for Listen |
