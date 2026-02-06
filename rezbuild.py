# -*- coding: utf-8 -*-
import os
import sys
import shutil
import subprocess

def run_cmd(cmd, cwd=None):
    print(f"[RUN] {cmd}")
    subprocess.run(cmd, cwd=cwd, shell=True, check=True)

def clean(path):
    if os.path.exists(path):
        for item in os.listdir(path):
            if item.endswith(".rxt"):
                continue
            full_path = os.path.join(path, item)
            if os.path.isdir(full_path):
                shutil.rmtree(full_path)
            else:
                os.remove(full_path)

def build(source_path, build_path, install_path, targets):
    version = os.environ.get("REZ_BUILD_PROJECT_VERSION", "0.7.0")
    src_dir = os.path.join(source_path, f"source/yaml-cpp-{version}")

    clean(build_path)
    if "install" in targets:
        install_path = f"/core/Linux/APPZ/packages/yaml_cpp/{version}"
        clean(install_path)

    os.makedirs(build_path, exist_ok=True)
    run_cmd(
        f"cmake {src_dir} "
        f"-DCMAKE_INSTALL_PREFIX={install_path} "
        f"-DCMAKE_BUILD_TYPE=Release "
        f"-DCMAKE_POSITION_INDEPENDENT_CODE=ON",
        cwd=build_path
    )

    run_cmd("cmake --build . --parallel", cwd=build_path)

    if "install" in targets:
        run_cmd("cmake --install .", cwd=build_path)
        shutil.copy(os.path.join(source_path, "package.py"), os.path.join(install_path, "package.py"))

    print("✅ yaml_cpp build completed.")

if __name__ == "__main__":
    build(
        source_path=os.environ["REZ_BUILD_SOURCE_PATH"],
        build_path=os.environ["REZ_BUILD_PATH"],
        install_path=os.environ["REZ_BUILD_INSTALL_PATH"],
        targets=sys.argv[1:]
    )

