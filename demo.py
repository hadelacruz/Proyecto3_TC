"""
Demostración visual completa del proyecto
Muestra todas las funcionalidades de ambas MTs
"""

from yaml_parser import YAMLParser
import time

def print_section_header(title, char='='):
    """Imprime un encabezado de sección"""
    print(f"\n{char * 70}")
    print(f" {title}")
    print(f"{char * 70}\n")

def demo_recognizer_detailed():
    """Demostración detallada de la MT Reconocedora"""
    print_section_header("DEMOSTRACIÓN: MÁQUINA DE TURING RECONOCEDORA", '=')
    
    print("📚 INFORMACIÓN DEL LENGUAJE")
    print("-" * 70)
    print("  Lenguaje: L = {a^n b^n | n >= 1}")
    print("  Descripción: Cadenas con igual cantidad de 'a's seguidas de 'b's")
    print("  Ejemplos válidos: ab, aabb, aaabbb, aaaabbbb, ...")
    print("  Ejemplos inválidos: aab, abb, ba, aabbb, ...")
    
    tm, inputs = YAMLParser.load_and_create('mt_recognizer.yaml')
    
    print("\n🔧 ESPECIFICACIÓN TÉCNICA")
    print("-" * 70)
    print(f"  Estados (Q): {', '.join(tm.states)}")
    print(f"  Alfabeto entrada (Σ): {{{', '.join(tm.input_alphabet)}}}")
    print(f"  Alfabeto cinta (Γ): {{{', '.join(tm.tape_alphabet)}}}")
    print(f"  Estado inicial (q₀): {tm.initial_state}")
    print(f"  Estados aceptación (F): {{{', '.join(tm.accept_states)}}}")
    print(f"  Número de transiciones: {len(tm.transitions)}")
    
    print_section_header("EJECUCIONES DETALLADAS", '-')
    
    # Cadenas aceptadas
    print("\n✅ CASOS ACEPTADOS (Longitud >= 5)\n")
    for i in range(2):
        print(f"{'·' * 70}")
        print(f"Caso {i+1}: Cadena = '{inputs[i]}'")
        print(f"{'·' * 70}")
        accepted, final_tape, steps = tm.run(inputs[i], verbose=True)
        time.sleep(0.5)
    
    # Cadenas rechazadas
    print("\n\n❌ CASOS RECHAZADOS (Longitud >= 5)\n")
    for i in range(2, 4):
        print(f"{'·' * 70}")
        print(f"Caso {i-1}: Cadena = '{inputs[i]}'")
        print(f"{'·' * 70}")
        accepted, final_tape, steps = tm.run(inputs[i], verbose=True)
        time.sleep(0.5)

def demo_alteration_detailed():
    """Demostración detallada de la MT Alteradora"""
    print_section_header("DEMOSTRACIÓN: MÁQUINA DE TURING ALTERADORA", '=')
    
    print("📚 INFORMACIÓN DE LA OPERACIÓN")
    print("-" * 70)
    print("  Operación: Invertir cadena binaria (reversa)")
    print("  Alfabeto: {0, 1}")
    print("  Ejemplos:")
    print("    • 101 → 101 (palíndromo)")
    print("    • 1100 → 0011")
    print("    • 10110 → 01101")
    
    tm, inputs = YAMLParser.load_and_create('mt_alteration.yaml')
    
    print("\n🔧 ESPECIFICACIÓN TÉCNICA")
    print("-" * 70)
    print(f"  Estados (Q): {', '.join(tm.states)}")
    print(f"  Alfabeto entrada (Σ): {{{', '.join(tm.input_alphabet)}}}")
    print(f"  Alfabeto cinta (Γ): {{{', '.join(tm.tape_alphabet)}}}")
    print(f"  Estado inicial (q₀): {tm.initial_state}")
    print(f"  Estados aceptación (F): {{{', '.join(tm.accept_states)}}}")
    print(f"  Número de transiciones: {len(tm.transitions)}")
    
    print_section_header("EJECUCIONES DETALLADAS", '-')
    
    expected_results = ["01101", "00011", "010101", "001111"]
    
    for i, test_input in enumerate(inputs):
        print(f"\n{'·' * 70}")
        print(f"Caso {i+1}: Cadena = '{test_input}'")
        print(f"Resultado esperado: '{expected_results[i]}'")
        print(f"{'·' * 70}")
        
        success, result, steps = tm.run_alteration(test_input, verbose=True)
        
        if success:
            print(f"\n{'*' * 70}")
            print(f"🔄 RESULTADO DE LA ALTERACIÓN:")
            print(f"   Entrada:  {test_input}")
            print(f"   Salida:   {result}")
            print(f"   Esperado: {expected_results[i]}")
            print(f"   Estado:   {'✓ CORRECTO' if result == expected_results[i] else '✗ INCORRECTO'}")
            print(f"{'*' * 70}")
        
        time.sleep(0.5)

def interactive_demo():
    """Demostración interactiva"""
    print_section_header("MODO DEMOSTRACIÓN INTERACTIVO", '=')
    
    while True:
        print("\n📋 OPCIONES DE DEMOSTRACIÓN:")
        print("-" * 70)
        print("  1. Demostración completa MT Reconocedora")
        print("  2. Demostración completa MT Alteradora")
        print("  3. Demostración completa (ambas)")
        print("  4. Probar cadena personalizada (Reconocedora)")
        print("  5. Probar cadena personalizada (Alteradora)")
        print("  6. Salir")
        print("-" * 70)
        
        choice = input("\nSeleccione opción: ").strip()
        
        if choice == '1':
            demo_recognizer_detailed()
        elif choice == '2':
            demo_alteration_detailed()
        elif choice == '3':
            demo_recognizer_detailed()
            print("\n\n")
            demo_alteration_detailed()
        elif choice == '4':
            tm, _ = YAMLParser.load_and_create('mt_recognizer.yaml')
            custom_input = input("\nIngrese cadena (alfabeto {a,b}): ").strip()
            print_section_header(f"PRUEBA PERSONALIZADA: '{custom_input}'", '-')
            tm.run(custom_input, verbose=True)
        elif choice == '5':
            tm, _ = YAMLParser.load_and_create('mt_alteration.yaml')
            custom_input = input("\nIngrese cadena binaria (alfabeto {0,1}): ").strip()
            print_section_header(f"PRUEBA PERSONALIZADA: '{custom_input}'", '-')
            success, result, steps = tm.run_alteration(custom_input, verbose=True)
            if success and result:
                print(f"\n{'*' * 70}")
                print(f"Entrada:  {custom_input}")
                print(f"Salida:   {result}")
                print(f"{'*' * 70}")
        elif choice == '6':
            print("\n¡Gracias por usar el simulador de Máquinas de Turing!")
            break
        else:
            print("\n❌ Opción inválida. Intente de nuevo.")
        
        if choice in ['1', '2', '3', '4', '5']:
            input("\n[Presione Enter para continuar...]")

if __name__ == "__main__":
    print("""
    ╔═══════════════════════════════════════════════════════════════════╗
    ║                                                                   ║
    ║         SIMULADOR DE MÁQUINAS DE TURING - PROYECTO 3             ║
    ║              Teoría de Computación - Sexto Semestre              ║
    ║                                                                   ║
    ╚═══════════════════════════════════════════════════════════════════╝
    """)
    
    interactive_demo()
