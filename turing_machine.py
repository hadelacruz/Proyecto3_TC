"""
Proyecto 3 - Teoría de Computación
Simulador de Máquinas de Turing de una cinta
"""

class TuringMachine:    
    def __init__(self, states, input_alphabet, tape_alphabet, initial_state, 
                 accept_states, transitions, blank_symbol='B'):
        """
        Inicializa la Máquina de Turing
        
        Args:
            states: Lista de estados
            input_alphabet: Alfabeto de entrada
            tape_alphabet: Alfabeto de la cinta
            initial_state: Estado inicial
            accept_states: Lista de estados de aceptación
            transitions: Lista de transiciones
            blank_symbol: Símbolo blanco (por defecto 'B')
        """
        self.states = states
        self.input_alphabet = input_alphabet
        self.tape_alphabet = tape_alphabet
        self.initial_state = initial_state
        self.accept_states = accept_states
        self.blank_symbol = blank_symbol
        
        # Estructurar transiciones como diccionario para acceso rápido (CACHE)
        # Formato: cada transición lee/escribe 2 símbolos [dato, cache]
        self.transitions = {}
        self.transition_cache = {}  # Cache para búsqueda O(1)
        
        for transition in transitions:
            state = transition['state']
            read_list = transition['read']
            write_list = transition['write']
            
            # Normalizar a listas si no lo son
            if not isinstance(read_list, list):
                read_list = [read_list]
            if not isinstance(write_list, list):
                write_list = [write_list]
            
            # Convertir a strings para consistencia
            read_list = [str(r) for r in read_list]
            write_list = [str(w) for w in write_list]
            
            # Asegurar que siempre haya 2 elementos (dato + cache)
            while len(read_list) < 2:
                read_list.append(self.blank_symbol)
            while len(write_list) < 2:
                write_list.append(self.blank_symbol)
            
            # Crear clave única para esta transición
            key = (state, tuple(read_list))
            
            # Guardar en cache para acceso O(1)
            self.transition_cache[key] = {
                'write': write_list,
                'move': transition['move'],
                'next': transition['next']
            }
            
            # También guardar en formato original
            self.transitions[key] = self.transition_cache[key]
    
    def initialize_tape(self, input_string):
        """
        Inicializa la cinta con la cadena de entrada
        Formato: cinta[i] contiene [dato, cache] como tupla de 2 elementos
        
        Args:
            input_string: Cadena de entrada
            
        Returns:
            Lista de tuplas representando la cinta
        """
        if not input_string:
            return [(self.blank_symbol, self.blank_symbol)]
        
        # Cada posición es [dato, cache], inicialmente cache = B
        return [(char, self.blank_symbol) for char in input_string]
    
    def get_transition(self, state, dato, cache):
        """
        Obtiene la transición para un estado y par [dato, cache] usando CACHE
        
        Args:
            state: Estado actual
            dato: Símbolo de dato leído
            cache: Símbolo de cache leído
            
        Returns:
            Diccionario con la transición o None si no existe
        """
        # Búsqueda directa en cache O(1)
        key = (state, (str(dato), str(cache)))
        if key in self.transition_cache:
            return self.transition_cache[key]
        
        return None
    
    def print_instantaneous_description(self, tape, head_position, current_state, step, file=None):
        """
        Imprime la descripción instantánea de la MT
        
        Args:
            tape: Cinta actual (lista de tuplas [dato, cache])
            head_position: Posición del cabezal
            current_state: Estado actual
            step: Número de paso
            file: Archivo donde escribir (None para consola)
        """
        # Mostrar la cinta - solo el dato (primera componente)
        tape_str = ''.join(cell[0] for cell in tape)
        
        # Mostrar cache (segunda componente)
        cache_str = ''.join(cell[1] for cell in tape)
        
        # Crear indicador de posición del cabezal
        pointer = ' ' * head_position + '^'
        
        output = f"\n--- Paso {step} ---\n"
        output += f"Estado: {current_state}\n"
        output += f"Dato:   {tape_str}\n"
        output += f"Cache:  {cache_str}\n"
        output += f"        {pointer}\n"
        output += f"Posicion del cabezal: {head_position}\n"
        
        if file:
            file.write(output)
        else:
            print(output, end='')
    
    def run(self, input_string, verbose=True, max_steps=1000, output_file=None):
        """
        Ejecuta la Máquina de Turing sobre una cadena de entrada
        
        Args:
            input_string: Cadena de entrada
            verbose: Si True, muestra las descripciones instantáneas
            max_steps: Número máximo de pasos para evitar loops infinitos
            output_file: Ruta del archivo donde guardar las descripciones (None para consola)
            
        Returns:
            Tupla (aceptada, cinta_final, pasos)
        """
        # Inicializar cinta y cabezal
        tape = self.initialize_tape(input_string)
        head_position = 0
        current_state = self.initial_state
        step = 0
        
        # Abrir archivo si se especificó
        file_handle = None
        if output_file and verbose:
            file_handle = open(output_file, 'w', encoding='utf-8')
            header = f"{'='*60}\n"
            header += f"EJECUTANDO MÁQUINA DE TURING\n"
            header += f"{'='*60}\n"
            header += f"Entrada: '{input_string}'\n"
            file_handle.write(header)
        elif verbose:
            print(f"\n{'='*60}")
            print(f"EJECUTANDO MÁQUINA DE TURING")
            print(f"{'='*60}")
            print(f"Entrada: '{input_string}'")
        
        if verbose:
            self.print_instantaneous_description(tape, head_position, current_state, step, file_handle)
        
        # Ejecutar la máquina
        while step < max_steps:
            # Verificar si llegamos a un estado de aceptación
            if current_state in self.accept_states:
                result_msg = f"\n{'='*60}\n"
                result_msg += f"[ACEPTADA] CADENA ACEPTADA\n"
                result_msg += f"{'='*60}\n"
                result_msg += f"Cinta final (dato): {''.join(cell[0] for cell in tape)}\n"
                result_msg += f"Pasos totales: {step}\n"
                
                if file_handle:
                    file_handle.write(result_msg)
                    file_handle.close()
                elif verbose:
                    print(result_msg, end='')
                return True, tape, step
            
            # Extender cinta si es necesario
            if head_position < 0:
                tape.insert(0, (self.blank_symbol, self.blank_symbol))
                head_position = 0
            elif head_position >= len(tape):
                tape.append((self.blank_symbol, self.blank_symbol))
            
            # Leer símbolos actuales [dato, cache]
            current_dato, current_cache = tape[head_position]
            
            # Buscar transición
            transition = self.get_transition(current_state, current_dato, current_cache)
            
            if transition is None:
                # No hay transición, rechazar
                result_msg = f"\n{'='*60}\n"
                result_msg += f"[RECHAZADA] CADENA RECHAZADA\n"
                result_msg += f"{'='*60}\n"
                result_msg += f"No existe transicion para ({current_state}, [{current_dato}, {current_cache}])\n"
                result_msg += f"Pasos totales: {step}\n"
                
                if file_handle:
                    file_handle.write(result_msg)
                    file_handle.close()
                elif verbose:
                    print(result_msg, end='')
                return False, tape, step
            
            # Aplicar transición
            write_list = transition['write']  # Siempre es una lista de 2 elementos
            move_direction = transition['move']
            next_state = transition['next']
            
            # Escribir en la cinta [dato, cache]
            tape[head_position] = (write_list[0], write_list[1])
            
            # Mover cabezal
            if move_direction == 'R':
                head_position += 1
            elif move_direction == 'L':
                head_position -= 1
            # Si es 'S', el cabezal no se mueve
            
            # Cambiar estado
            current_state = next_state
            
            step += 1
            
            if verbose:
                self.print_instantaneous_description(tape, head_position, current_state, step, file_handle)
        
        # Si llegamos aquí, excedimos el máximo de pasos
        result_msg = f"\n{'='*60}\n"
        result_msg += f"[RECHAZADA] CADENA RECHAZADA (maximo de pasos excedido)\n"
        result_msg += f"{'='*60}\n"
        
        if file_handle:
            file_handle.write(result_msg)
            file_handle.close()
        elif verbose:
            print(result_msg, end='')
        return False, tape, step
    
    def run_alteration(self, input_string, verbose=True, max_steps=1000, output_file=None):
        """
        Ejecuta la Máquina de Turing alteradora y retorna la cinta final
        
        Args:
            input_string: Cadena de entrada
            verbose: Si True, muestra las descripciones instantáneas
            max_steps: Número máximo de pasos
            output_file: Ruta del archivo donde guardar las descripciones (None para consola)
            
        Returns:
            Tupla (éxito, cadena_alterada, pasos)
        """
        accepted, final_tape, steps = self.run(input_string, verbose, max_steps, output_file)
        
        if accepted:
            # Extraer la cadena alterada (solo dato, sin blancos/marcadores)
            result = ''.join(cell[0] for cell in final_tape)
            result = result.replace(self.blank_symbol, '').replace('X', '').replace('#', '')
            return True, result, steps
        else:
            return False, None, steps
