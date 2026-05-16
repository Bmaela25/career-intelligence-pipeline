import pandas as pd
import re

df = pd.read_excel('JobTracker.xlsx')

# Corrigir Contract Type
df['Contract Type'] = df['Contract']
df = df.drop(columns=['Contract', 'Type'])

# Limpar Applicants Count
def clean_applicants(val):
    if pd.isna(val): return None
    val = str(val)
    if 'first 25' in val.lower(): return 25
    if 'over 200' in val.lower(): return 200
    match = re.search(r'\d+', val)
    return int(match.group()) if match else None

df['Applicants Count'] = df['Applicants'].apply(clean_applicants)

# Limpar localizações
location_mapping = {
    'London Area, United Kingdom': 'London, United Kingdom',
    'City Of London, England, United Kingdom': 'London, United Kingdom',
    'London, England, United Kingdom': 'London, United Kingdom',
    'Greater Bristol Area, United Kingdom': 'Bristol, United Kingdom',
    'Reading, England, United Kingdom': 'Reading, United Kingdom',
    'Île-de-France, France': 'Paris, France',
    'Greater Paris Metropolitan Region': 'Paris, France',
    'Paris, Île-de-France, France': 'Paris, France',
    'Issy-les-Moulineaux, Île-de-France, France': 'Paris, France',
    'Gradignan, Nouvelle-Aquitaine, France': 'France (Other)',
    'Brussels Metropolitan Area': 'Brussels, Belgium',
    'Brussels Region, Belgium': 'Brussels, Belgium',
    'Brussels, Brussels Region, Belgium': 'Brussels, Belgium',
    'Antwerp, Flemish Region, Belgium': 'Antwerp, Belgium',
    'Milan, Lombardy, Italy': 'Milan, Italy',
    'Rome, Latium, Italy': 'Rome, Italy',
    'Cologne, North Rhine-Westphalia, Germany': 'Cologne, Germany',
    'Munich, Bavaria, Germany': 'Munich, Germany',
    'Greater Munich Metropolitan Area': 'Munich, Germany',
    'Nuremberg, Bavaria, Germany': 'Nuremberg, Germany',
    'Berlin, Berlin, Germany': 'Berlin, Germany',
    'Vienna, Vienna, Austria': 'Vienna, Austria',
    'Warsaw, Mazowieckie, Poland': 'Warsaw, Poland',
    'Tallinn, Harjumaa, Estonia': 'Tallinn, Estonia',
    'Vilnius, Vilniaus, Lithuania': 'Vilnius, Lithuania',
    'Barcelona, Catalonia, Spain': 'Barcelona, Spain',
    'Málaga, Andalusia, Spain': 'Malaga, Spain',
    'Madrid, Community of Madrid, Spain': 'Madrid, Spain',
    'Cork, County Cork, Ireland': 'Cork, Ireland',
    'Luxembourg, Luxembourg, Luxembourg': 'Luxembourg',
    'Luxembourg, Luxembourg': 'Luxembourg',
    'Lisbon Metropolitan Area': 'Lisbon, Portugal',
    'Kryoneri, Attiki, Greece': 'Athens Area, Greece',
}

df['Location'] = df['Location'].replace(location_mapping)

# Remover coluna Status
df = df.drop(columns=['Status'])

# Reordenar colunas
cols = ['Job Title', 'Company', 'Location', 'Job URL', 'Description',
        'Date Added', 'Contract Type', 'Work Type', 'Sector', 'Experience Level',
        'Applicants', 'Applicants Count', 'Apply Type', 'Poster Name', 'Poster URL']
df = df[cols]

print("Colunas finais:", df.columns.tolist())
print("Shape:", df.shape)
print(df[['Location', 'Applicants Count']].head(10))

df.to_excel('JobTracker_final.xlsx', index=False)
print("\nFicheiro guardado: JobTracker_final.xlsx")