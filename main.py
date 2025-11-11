"""
Proyecto 3 - Teoría de Computación
Programa principal para ejecutar las Máquinas de Turing
"""

from yaml_parser import YAMLParser
import sys

def print_header(title):
    print("\n" + "="*70)
    print(f" {title}")
    print("="*70)

def run_recognizer():
    print_header("MÁQUINA DE TURING RECONOCEDORA")
    print("\nLenguaje: L = {a^n b^n | n >= 1}")
    print("Descripción: Reconoce cadenas con el mismo número de a's seguidas de b's")
    
    # Cargar la MT desde el archivo YAML
    tm, inputs = YAMLParser.load_and_create('mt_recognizer/mt_recognizer.yaml')
    
    print("\nInformación de la Máquina:")
    print(f"  - Estados: {tm.states}")
    print(f"  - Alfabeto de entrada: {tm.input_alphabet}")
    print(f"  - Alfabeto de cinta: {tm.tape_alphabet}")
    print(f"  - Estado inicial: {tm.initial_state}")
    print(f"  - Estados de aceptación: {tm.accept_states}")
    print(f"  - Número de transiciones: {len(tm.transitions)}")
    
    # Ejecutar sobre las cadenas de prueba
    print("\n" + "-"*70)
    print("CADENAS QUE DEBEN SER ACEPTADAS:")
    print("-"*70)
    
    for i in range(2):
        input_str = inputs[i]
        output_file = f"mt_recognizer/ejecucion_{i+1}_aceptada.txt"
        accepted, _, steps = tm.run(input_str, verbose=True, output_file=output_file)
        status = "ACEPTADA" if accepted else "RECHAZADA"
        print(f"  '{input_str}' -> {status} ({steps} pasos) -> Guardado en {output_file}")
    
    print("\n" + "-"*70)
    print("CADENAS QUE DEBEN SER RECHAZADAS:")
    print("-"*70)
    
    for i in range(2, 4):
        input_str = inputs[i]
        output_file = f"mt_recognizer/ejecucion_{i+1}_rechazada.txt"
        accepted, _, steps = tm.run(input_str, verbose=True, output_file=output_file)
        status = "RECHAZADA" if not accepted else "ACEPTADA"
        print(f"  '{input_str}' -> {status} ({steps} pasos) -> Guardado en {output_file}")

def run_alteration():
    print_header("MÁQUINA DE TURING ALTERADORA")
    print("\nOperación: Duplicar una cadena binaria")
    print("Descripción: Toma una cadena de 0's y 1's y la duplica")
    print("Ejemplo: 10110 -> 1011010110")
    
    # Cargar la MT desde el archivo YAML
    tm, inputs = YAMLParser.load_and_create('mt_alteration/mt_alteration.yaml')
    
    print("\nInformación de la Máquina:")
    print(f"  - Estados: {tm.states}")
    print(f"  - Alfabeto de entrada: {tm.input_alphabet}")
    print(f"  - Alfabeto de cinta: {tm.tape_alphabet}")
    print(f"  - Estado inicial: {tm.initial_state}")
    print(f"  - Estados de aceptación: {tm.accept_states}")
    print(f"  - Número de transiciones: {len(tm.transitions)}")
    
    # Ejecutar sobre las 4 cadenas de prueba
    print("\n" + "-"*70)
    print("EJECUCIONES DE ALTERACIÓN:")
    print("-"*70)
    
    for idx, input_str in enumerate(inputs):
        output_file = f"mt_alteration/ejecucion_{idx+1}.txt"
        success, result, steps = tm.run_alteration(input_str, verbose=True, output_file=output_file)
        if success and result:
            print(f"\n  Entrada:  '{input_str}'")
            print(f"  Salida:   '{result}'")
            print(f"  Pasos:    {steps}")
            print(f"  Archivo:  {output_file}")

def main():
    print("\n" + "="*70)
    print(" PROYECTO 3 - TEORÍA DE COMPUTACIÓN")
    print(" Simulador de Máquinas de Turing")
    print("="*70)
    
    while True:
        print("-"*70)
        print("MENÚ PRINCIPAL:")
        print("-"*70)
        print("1. Ejecutar MT Reconocedora (a^n b^n c^n)")
        print("2. Ejecutar MT Alteradora (duplicar cadena binaria)")
        print("3. Ejecutar ambas")
        print("4. Salir")
        print("-"*70)
        
        choice = input("\nSeleccione una opción: ").strip()
        
        if choice == '1':
            run_recognizer()
        elif choice == '2':
            run_alteration()
        elif choice == '3':
            run_recognizer()
            print("\n\n")
            run_alteration()
        elif choice == '4':
            print("\n¡Hasta luego!")
            break
        else:
            print("\nOpción inválida. Por favor intente de nuevo.")
        
        input("\nPresione Enter para continuar...")

if __name__ == "__main__":
    main()
