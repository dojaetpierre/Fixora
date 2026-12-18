import hashlib
from core.integrity import ManifestFile
from core.scanner import scan_folder
def test_detects_missing_changed_and_unexpected(tmp_path):
    (tmp_path/'ok.txt').write_text('changed'); (tmp_path/'extra.txt').write_text('x')
    manifest={'ok.txt':ManifestFile('ok.txt',hashlib.sha256(b'expected').hexdigest()),'gone.txt':ManifestFile('gone.txt','0'*64)}
    kinds={i.kind for i in scan_folder(tmp_path,manifest).issues}
    assert {'hash_mismatch','missing_file','unexpected_file'} <= kinds
