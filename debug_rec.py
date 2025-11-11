from yaml_parser import YAMLParser

tm, inputs = YAMLParser.load_and_create('mt_recognizer.yaml')

print("Probando 'aaabbb'...")
accepted, _, steps = tm.run("aaabbb", verbose=True, max_steps=50)
print(f"\nResultado: {'ACEPTADA' if accepted else 'RECHAZADA'}")
