"""
Parser de archivos YAML para configuración de Máquinas de Turing
"""

import yaml
from turing_machine import TuringMachine

class YAMLParser:
    """
    Clase para parsear archivos YAML de configuración de MT
    """
    
    @staticmethod
    def parse_file(filename):
        """
        Lee y parsea un archivo YAML de configuración de MT
        
        Args:
            filename: Nombre del archivo YAML
            
        Returns:
            Diccionario con la configuración parseada
        """
        with open(filename, 'r', encoding='utf-8') as file:
            config = yaml.safe_load(file)
        return config
    
    @staticmethod
    def create_turing_machine(config):
        """
        Crea una instancia de TuringMachine desde una configuración
        
        Args:
            config: Diccionario con la configuración
            
        Returns:
            Instancia de TuringMachine
        """
        mt_config = config['mt']
        
        return TuringMachine(
            states=mt_config['states'],
            input_alphabet=mt_config['input_alphabet'],
            tape_alphabet=mt_config['tape_alphabet'],
            initial_state=mt_config['initial_state'],
            accept_states=mt_config['accept_states'],
            transitions=mt_config['transitions'],
            blank_symbol=mt_config.get('blank_symbol', 'B')
        )
    
    @staticmethod
    def get_inputs(config):
        """
        Obtiene las cadenas de entrada desde la configuración
        
        Args:
            config: Diccionario con la configuración
            
        Returns:
            Lista de cadenas de entrada
        """
        return config.get('inputs', [])
    
    @staticmethod
    def load_and_create(filename):
        """
        Carga un archivo YAML y crea la MT
        
        Args:
            filename: Nombre del archivo YAML
            
        Returns:
            Tupla (TuringMachine, lista_de_inputs)
        """
        config = YAMLParser.parse_file(filename)
        tm = YAMLParser.create_turing_machine(config)
        inputs = YAMLParser.get_inputs(config)
        return tm, inputs
