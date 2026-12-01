import tarfile
import zipfile
from pathlib import Path

from tools.check_dist import forbidden, members


def test_sdk_files_in_a_wheel_or_sdist_are_found(tmp_path: Path) -> None:
    wheel = tmp_path / "steamctypes-1.0-py3-none-any.whl"
    with zipfile.ZipFile(wheel, "w") as archive:
        archive.writestr("steamctypes/__init__.py", "")
        archive.writestr("steamctypes/steam_api64.dll", "")
    source = tmp_path / "steam_api.json"
    source.write_text("{}")
    sdist = tmp_path / "steamctypes-1.0.tar.gz"
    with tarfile.open(sdist, "w:gz") as archive:
        archive.add(source, "steamctypes-1.0/src/steamctypes/steam_api.json")
        archive.add(source, "steamctypes-1.0/vendor/libsteam_api.so.1")

    assert forbidden(members(wheel)) == ["steamctypes/steam_api64.dll"]
    assert forbidden(members(sdist)) == [
        "steamctypes-1.0/src/steamctypes/steam_api.json",
        "steamctypes-1.0/vendor/libsteam_api.so.1",
    ]
