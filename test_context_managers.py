from advanced_lib.context_managers import SafeFile

def test_safe_file(tmp_path):
    file_path = tmp_path / "test.txt"
    with SafeFile(file_path, "w") as f:
        f.write("hello")

    with open(file_path) as f:
        assert f.read() == "hello"
