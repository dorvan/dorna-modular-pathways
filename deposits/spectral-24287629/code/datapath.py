#!/usr/bin/env python3
"""Locate shipped input files across layouts.

Search order for inp('zeros_T300.json'):
  1. <cwd>/zeros_T300.json            (pipeline run from one directory)
  2. <cwd>/data/zeros_T300.json       (deposit root as cwd)
  3. <script_dir>/../data/...        (script inside deposit code/)
  4. <script_dir>/data/...           (script inside a data/-style dir)
"""
import os

_HERE = os.path.dirname(os.path.abspath(__file__))

def inp(name):
    for c in (name,
              os.path.join('data', name),
              os.path.join(_HERE, '..', 'data', name),
              os.path.join(_HERE, 'data', name)):
        if os.path.exists(c):
            return c
    raise FileNotFoundError(name)
