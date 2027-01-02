import xml.etree.ElementTree as ET

data = '''
<rubrica>
  <contatto>
    <nome>Gaia</nome>
    <telefono>02 1234567</telefono>
  </contatto>
  <contatto>
    <nome>Marco</nome>
    <telefono>06 7654321</telefono>
  </contatto>
</rubrica>'''

tree = ET.fromstring(data)
contacts = tree.findall('contatto')
print('Numero di contatti:', len(contacts))
for contact in contacts:
    name = contact.find('nome').text
    phone = contact.find('telefono').text
    print(name, '->', phone)
