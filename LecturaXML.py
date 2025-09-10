from lxml import etree
from Lista import Lista


class LecturaXML:
    def __init__(self, ruta_archivo):
        self.ruta_archivo = ruta_archivo
        self.lista_drones = Lista()
        self.lista_invernaderos = Lista()
        self.root = None
    
    
    def cargar_xml(self):
        """Carga el archivo XML y retorna True si fue exitoso"""
        try:
            # Verificar que el archivo existe
            import os
            if not os.path.exists(self.ruta_archivo):
                print(f"Error: El archivo {self.ruta_archivo} no existe")
                return False
            
            # Parsear el XML
            tree = etree.parse(self.ruta_archivo)
            self.root = tree.getroot()
            print(f"XML cargado exitosamente. Elemento raíz: {self.root.tag}")
            return True
            
        except etree.XMLSyntaxError as e:
            print(f"Error de sintaxis XML: {e}")
            return False
        except FileNotFoundError:
            print(f"El archivo no se encontró: {self.ruta_archivo}")
            return False
        except Exception as e:
            print(f"Ocurrió un error al cargar el XML: {e}")
            return False
    
    
    def obtener_invernaderos(self):
        """Obtiene la lista de invernaderos del XML usando la clase Lista"""
        if self.root is None:
            print("Error: XML no cargado. Llama primero a cargar_xml()")
            return Lista()  # Retornar Lista vacía en lugar de []
        
        try:
            invernaderos = self.root.xpath('//listaInvernaderos/invernadero/@nombre')
            # Limpiar la lista antes de llenarla
            self.lista_invernaderos = Lista()
            print('funcion obtener_invernaderos')
            for invernadero in invernaderos:
                if invernadero:
                    self.lista_invernaderos.agregar(invernadero)
                    print(f"Invernadero: {invernadero}")
            
            return self.lista_invernaderos
            
        except Exception as e:
            print(f"Error al obtener invernaderos: {e}")
            return Lista()  # Retornar Lista vacía en lugar de []
    
    
    def obtener_drones(self):
        """Obtiene la lista de drones del XML usando la clase Lista"""
        if self.root is None:
            print("Error: XML no cargado. Llama primero a cargar_xml()")
            return Lista()  # Retornar Lista vacía en lugar de []
        
        try:
            drones = self.root.xpath('//listaDrones/dron')
            # Limpiar la lista antes de llenarla
            self.lista_drones = Lista()
            print('funcion obtener_drones')
            for dron in drones:
                id_dron = dron.get('id')
                nombre_dron = dron.get('nombre')
                
                if id_dron and nombre_dron:
                    dron_info = {'id': id_dron, 'nombre': nombre_dron}
                    self.lista_drones.agregar(dron_info)
                    print(f"Dron - ID: {id_dron}, Nombre: {nombre_dron}")
            
            return self.lista_drones
            
        except Exception as e:
            print(f"Error al obtener drones: {e}")
            return Lista()  # Retornar Lista vacía en lugar de []
    
    
    def procesar_xml(self):
        """Método principal que carga y procesa todo el XML"""
        print("=== Iniciando procesamiento del XML ===")
        
        if not self.cargar_xml():
            print("No se pudo cargar el XML")
            return False
        
        print("\n--- Procesando Invernaderos ---")
        invernaderos = self.obtener_invernaderos()
        actual = invernaderos.primero
        print('funcion procesar_xml')
        while actual:
            if actual:
                print(f"Invernadero: {actual.valor}")
            actual = actual.siguiente
        
        print("\n--- Procesando Drones ---")
        drones = self.obtener_drones()
        actual = drones.primero
        print('funcion procesar_xml')
        while actual:
            if actual:
                print(f"Dron - ID: {actual.valor['id']}, Nombre: {actual.valor['nombre']}")
            actual = actual.siguiente