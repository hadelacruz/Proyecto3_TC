"""
Script de pruebas automatizado para verificar el funcionamiento
de ambas Máquinas de Turing
"""

from yaml_parser import YAMLParser

def test_recognizer():
    """Prueba la MT Reconocedora"""
    print("\n" + "="*70)
    print(" PRUEBAS AUTOMÁTICAS - MT RECONOCEDORA")
    print("="*70)
    
    tm, inputs = YAMLParser.load_and_create('mt_recognizer.yaml')
    
    # Cadenas que deben ser aceptadas
    accepted_strings = inputs[:2]
    # Cadenas que deben ser rechazadas
    rejected_strings = inputs[2:]
    
    print("\nProbando cadenas que DEBEN SER ACEPTADAS:")
    print("-" * 70)
    
    all_passed = True
    for test_input in accepted_strings:
        accepted, _, steps = tm.run(test_input, verbose=False)
        status = "[PASS]" if accepted else "[FAIL]"
        print(f"  {status} - '{test_input}' -> {'ACEPTADA' if accepted else 'RECHAZADA'} ({steps} pasos)")
        if not accepted:
            all_passed = False
    
    print("\nProbando cadenas que DEBEN SER RECHAZADAS:")
    print("-" * 70)
    
    for test_input in rejected_strings:
        accepted, _, steps = tm.run(test_input, verbose=False)
        status = "[PASS]" if not accepted else "[FAIL]"
        print(f"  {status} - '{test_input}' -> {'RECHAZADA' if not accepted else 'ACEPTADA'} ({steps} pasos)")
        if accepted:
            all_passed = False
    
    print("\n" + "="*70)
    if all_passed:
        print(" [PASS] TODAS LAS PRUEBAS PASARON")
    else:
        print(" [FAIL] ALGUNAS PRUEBAS FALLARON")
    print("="*70)
    
    return all_passed

def test_alteration():
    """Prueba la MT Alteradora"""
    print("\n" + "="*70)
    print(" PRUEBAS AUTOMÁTICAS - MT ALTERADORA")
    print("="*70)
    
    tm, inputs = YAMLParser.load_and_create('mt_alteration.yaml')
    
    # Resultados esperados (duplicados)
    expected_results = [
        "1011010110",     # duplicado de "10110"
        "1100011000",     # duplicado de "11000"
        "101010101010",   # duplicado de "101010"
        "111100111100"    # duplicado de "111100"
    ]
    
    print("\nProbando alteraciones (duplicacion de cadenas):")
    print("-" * 70)
    
    all_passed = True
    for i, test_input in enumerate(inputs):
        success, result, steps = tm.run_alteration(test_input, verbose=False)
        expected = expected_results[i]
        
        if success and result == expected:
            status = "[PASS]"
            print(f"  {status} - '{test_input}' -> '{result}' (esperado: '{expected}') ({steps} pasos)")
        else:
            status = "[FAIL]"
            print(f"  {status} - '{test_input}' -> '{result}' (esperado: '{expected}')")
            all_passed = False
    
    print("\n" + "="*70)
    if all_passed:
        print(" [PASS] TODAS LAS PRUEBAS PASARON")
    else:
        print(" [FAIL] ALGUNAS PRUEBAS FALLARON")
    print("="*70)
    
    return all_passed

def run_all_tests():
    """Ejecuta todas las pruebas"""
    print("\n" + "="*70)
    print(" SUITE DE PRUEBAS COMPLETA")
    print(" Proyecto 3 - Teoría de Computación")
    print("="*70)
    
    recognizer_passed = test_recognizer()
    alteration_passed = test_alteration()
    
    print("\n\n" + "="*70)
    print(" RESUMEN DE PRUEBAS")
    print("="*70)
    print(f"  MT Reconocedora: {'[PASSED]' if recognizer_passed else '[FAILED]'}")
    print(f"  MT Alteradora:   {'[PASSED]' if alteration_passed else '[FAILED]'}")
    print("="*70)
    
    if recognizer_passed and alteration_passed:
        print("\n  [SUCCESS] TODAS LAS PRUEBAS PASARON EXITOSAMENTE!")
    else:
        print("\n  [WARNING] Algunas pruebas fallaron. Revisar implementacion.")
    print()

if __name__ == "__main__":
    run_all_tests()
