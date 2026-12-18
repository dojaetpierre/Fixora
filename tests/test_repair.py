from core.backup import BackupManager
def test_backup_and_restore(tmp_path):
    source=tmp_path/'file.txt'; source.write_text('original'); manager=BackupManager(tmp_path/'backups')
    saved=manager.backup(source); source.write_text('broken'); manager.restore(saved,source)
    assert source.read_text()=='original'
