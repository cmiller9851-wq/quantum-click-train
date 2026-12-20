import pathlib, re, subprocess, os
ROOT=pathlib.Path(__file__).resolve().parents[1]
def test_no_hardcoded_signing_key():
    t=(ROOT/"scripts/run_pipeline.sh").read_text()
    assert not re.search(r"STACK_SIGNING_KEY\s*=\s*[^$\s]",t)
    assert "protocol.key" not in t
    assert "SAMPLE_DATA" not in t
    assert "${STACK_SIGNING_KEY:?" in t
def test_pipeline_fails_closed_without_env():
    env={k:v for k,v in os.environ.items() if k!="STACK_SIGNING_KEY"}
    r=subprocess.run(["bash","scripts/run_pipeline.sh"],cwd=ROOT,env=env,capture_output=True,text=True)
    assert r.returncode!=0
def test_mesh_filename_is_plain_ascii():
    assert (ROOT/"src/cra_quantum_mesh.py").exists()
