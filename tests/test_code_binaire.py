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

def test_plus():
    code_binaire_1 = CodeBinaire(Bit.BIT_0)
    code_binaire_2 = CodeBinaire(Bit.BIT_1)
    assert code_binaire_1 + code_binaire_2 == CodeBinaire(Bit.BIT_0,Bit.BIT_1)
    with pytest.raises(TypeError):
    	code_binaire_1 + "pas un code binaire"
    	
def test_len():
    #par codes binaires créés à partir de bits
    assert len(CodeBinaire(Bit.BIT_0)) == 1
    assert len(CodeBinaire(Bit.BIT_0, Bit.BIT_1)) == 2
    
    #par ajout de bits 
    code_binaire = CodeBinaire(Bit.BIT_0)
    code_binaire.ajouter(Bit.BIT_1)
    assert len(code_binaire) == 2
    
    #par concaténation de code binaire
    code_binaire_plus = code_binaire + CodeBinaire(Bit.BIT_0, Bit.BIT_1)
    assert len(code_binaire_plus) == 4
    
def test_suppression_trop_de_bits():
    code_binaire = CodeBinaire(Bit.BIT_0)
    with pytest.raises(AuMoinsUnBitErreur):
        del code_binaire[0]
        
def test_representation_formelle():
    code_binaire = CodeBinaire(Bit.BIT_0, Bit.BIT_1)
    assert eval(repr(code_binaire)) == code_binaire

def test_representation_informelle():
    code_binaire = CodeBinaire(Bit.BIT_0, Bit.BIT_1)
    assert str(code_binaire) == "01"

