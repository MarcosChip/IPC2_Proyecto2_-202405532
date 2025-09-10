from lxml import etree

def leer_xml(ruta_archivo):
    try:
        tree = etree.parse(ruta_archivo)
        root = tree.getroot()

        drones = root.xpath('//listaDrones/dron')
    
        for dron in drones:
            id_dron = dron.get('id')
            nombre_dron = dron.get('nombre')
            print(f"Dron ID: {id_dron}, Nombre: {nombre_dron}")

        lista_invernadero = root.xpath('//listaInvernaderos/invernadero')
    
        for invernadero in lista_invernadero:
            nombre_invernadero = invernadero.get('nombre')
            hileras = invernadero.find('numeroHileras').text
            plantasXhilera = invernadero.find('plantasXhilera').text
            print(f"Invernadero: {nombre_invernadero}, Hileras: {hileras}, Plantas por Hilera: {plantasXhilera}")

            plantas = invernadero.xpath('.//listaPlantas/planta')
    
            for planta in plantas:
                hilera_planta = planta.get('hilera')
                posicion_planta = planta.get('posicion')
                litrosAgua = planta.get('litrosAgua')
                gramosFertilizante = planta.get('gramosFertilizante')
                tipo_planta = planta.text 
                print(f"Planta: {tipo_planta}, Hilera: {hilera_planta}, Posicion: {posicion_planta}, Litros de Agua: {litrosAgua}, Gramos de Fertilizante: {gramosFertilizante}")

            asignacion_drones = invernadero.xpath('.//asignacionDrones/dron')
    
            for dron in asignacion_drones:
                dron_id = dron.get('id')
                dron_hilera = dron.get('hilera')
                print(f"Dron Asignado ID: {dron_id}, Hilera: {dron_hilera}")
        
            plan_riegos = invernadero.xpath('.//planesRiego/plan')
    
            for plan in plan_riegos:
                nombre = plan.get('nombre')   
                ruta = plan.text.strip()
                print(f"Plan de Riego: {nombre}, Ruta: {ruta}") 
                
                
    except FileNotFoundError:
        print(f"El archivo no se encontró: {ruta_archivo}")
    except Exception as e:
        print(f"Ocurrió un error: {e}") 
        
print("Ingresa la ruta del archivo XML:")
ruta_archivo = input()        
leer_xml(ruta_archivo)