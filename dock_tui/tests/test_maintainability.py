from app import DockerTUI


def test_runtime_parsers_with_pytest_fixture(fake_client):
    app = DockerTUI()
    container = fake_client._containers[0]

    assert app._parse_env(["PORT=8080", "EMPTY="]) == {"PORT": "8080", "EMPTY": ""}
    assert app._parse_ports({"80/tcp": [{"HostIp": "127.0.0.1", "HostPort": "8080"}]}) == {
        "80/tcp": ("127.0.0.1", "8080")
    }
    assert app._format_runtime(container.attrs) == "unknown | restarts 0"