from pathlib import Path
APP_DIR=Path.home()/'.fixora'; APP_DIR.mkdir(exist_ok=True)
DB_PATH=APP_DIR/'fixora.db'; BACKUP_DIR=APP_DIR/'backups'; REPORT_DIR=APP_DIR/'reports'; REPORT_DIR.mkdir(exist_ok=True)
