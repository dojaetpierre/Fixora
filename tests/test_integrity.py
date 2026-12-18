import hashlib
from core.integrity import sha256_file, load_manifest
def test_hash_and_manifest(tmp_path):
    file=tmp_path/'a.bin'; file.write_bytes(b'fixora')
    assert sha256_file(file)==hashlib.sha256(b'fixora').hexdigest()
    manifest=tmp_path/'m.json'; manifest.write_text('[{"path":"a.bin","sha256":"'+sha256_file(file)+'","size":6}]')
    assert load_manifest(manifest)['a.bin'].size==6
