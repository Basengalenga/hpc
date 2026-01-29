import csv
import math

def get_locations():
    """Lee las estaciones y sus coordenadas desde un archivo CSV."""
    with open("locations.csv", "rt") as f:
        reader = csv.reader(f)
        header = next(reader)
        
        # Obtenemos los índices una sola vez fuera del bucle por eficiencia
        idx_station = header.index("STATION")
        idx_lat = header.index("LATITUDE")
        idx_lon = header.index("LONGITUDE")
        
        for row in reader:
            station = row[idx_station]
            lat = float(row[idx_lat])
            lon = float(row[idx_lon])
            yield station, (lat, lon)

@profile
def get_distance(p1, p2):
    """Calcula la distancia Haversine entre dos puntos (lat, lon)."""
    lat1, lon1 = p1
    lat2, lon2 = p2
    
    lat_dist = math.radians(lat2 - lat1)
    lon_dist = math.radians(lon2 - lon1)
    
    a = (
        math.sin(lat_dist / 2)**2 +
        math.cos(math.radians(lat1)) * math.cos(math.radians(lat2)) *
        math.sin(lon_dist / 2)**2
    )
    
    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))
    earth_radius = 6371  # Radio de la Tierra en kilómetros
    return earth_radius * c

def get_distances(stations, locations):
    """Calcula las distancias entre todos los pares de estaciones."""
    distances = {}
    for first_i in range(len(stations) - 1):
        first_station = stations[first_i]
        first_location = locations[first_station]
        
        for second_i in range(first_i + 1, len(stations)): # Empezamos en i+1 para evitar p1 con p1
            second_station = stations[second_i]
            second_location = locations[second_station]
            
            distances[(first_station, second_station)] = get_distance(
                first_location, second_location
            )
    return distances

# --- Ejecución principal ---
if __name__ == "__main__":
    # Cargar datos
    locations = {station: (lat, lon) for station, (lat, lon) in get_locations()}
    stations = sorted(locations.keys())[:1000]
    
    # Calcular matriz de distancias
    distances = get_distances(stations, locations)