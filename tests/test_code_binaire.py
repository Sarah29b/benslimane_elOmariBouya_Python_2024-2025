#!/usr/bin/python3
# @u:file test_code_binaire.py

import pytest
from huffman.code_binaire import Bit, CodeBinaire, AuMoinsUnBitErreur

def test_egalite_code_binaire():
    assert CodeBinaire(Bit.BIT_0) == CodeBinaire(Bit.BIT_0)
    assert CodeBinaire(Bit.BIT_0, Bit.BIT_1) == CodeBinaire(Bit.BIT_0, Bit.BIT_1)
    assert CodeBinaire(Bit.BIT_0) != CodeBinaire(Bit.BIT_1)

def test_ajout_bit():
    c = CodeBinaire(Bit.BIT_0)
    c.ajouter(Bit.BIT_1)
    assert c.bits == (Bit.BIT_0, Bit.BIT_1)

def test_index_lecture():
    c = CodeBinaire(Bit.BIT_0, Bit.BIT_1, Bit.BIT_0, Bit.BIT_1)
    assert c[0] == Bit.BIT_0
    assert c[1] == Bit.BIT_1
    assert c[1:] == CodeBinaire(Bit.BIT_1, Bit.BIT_0, Bit.BIT_1)
    assert c[:] == CodeBinaire(Bit.BIT_0, Bit.BIT_1, Bit.BIT_0, Bit.BIT_1)

def test_index_ecriture():
    cb = CodeBinaire(Bit.BIT_0, Bit.BIT_1, Bit.BIT_1)
    cb[0] = Bit.BIT_1
    assert cb[0] == Bit.BIT_1
    cb[:] = CodeBinaire(Bit.BIT_0, Bit.BIT_0)
    assert cb.bits == (Bit.BIT_0, Bit.BIT_0)
    cb[:] = CodeBinaire(Bit.BIT_0, Bit.BIT_1, Bit.BIT_0)
    assert cb == CodeBinaire(Bit.BIT_0, Bit.BIT_1, Bit.BIT_0)

def test_suppression():
    cb = CodeBinaire(Bit.BIT_0, Bit.BIT_1, Bit.BIT_1)
    del cb[1]
    assert cb.bits == (Bit.BIT_0, Bit.BIT_1)
    cb = CodeBinaire(Bit.BIT_0, Bit.BIT_1, Bit.BIT_1)
    del cb[1:]
    print(cb.bits)
    assert cb.bits == (Bit.BIT_0,)

