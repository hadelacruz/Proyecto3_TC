from yaml_parser import YAMLParser

tm, inputs = YAMLParser.load_and_create('mt_alteration.yaml')

print("Probando con '101'...")
success, result, steps = tm.run_alteration("101", verbose=True, max_steps=500)
print(f"\nResultado: success={success}, result={result}, steps={steps}")
print(f"Esperado: '101101'")
