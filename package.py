# -*- coding: utf-8 -*-
name = "yaml_cpp"
version = "0.7.0"
authors = ["Jbeder"]
description = "A YAML parser and emitter in C++"

build_requires = [
    "cmake-3.26.5",
    "gcc-11.5.0"
]

build_command = "python {root}/rezbuild.py {install}"

def commands():
    env.YAML_CPP_ROOT = "{root}"
    env.CPATH.prepend("{root}/include")
    env.LD_LIBRARY_PATH.prepend("{root}/lib64")
    env.LIBRARY_PATH.prepend("{root}/lib64")

