# XML Schema
<?xml version="1.0" encoding="UTF-8"?>
<xs:schema xmlns:xs="http://www.w3.org/2001/XMLSchema">

    <xs:element name="planesFitness">
        <xs:complexType>
            <xs:sequence>
                <xs:element name="titulo" type="xs:string"/>
                <xs:element name="descripcion" type="xs:string" minOccurs="0"/>
                <xs:element name="dificultad">
                    <xs:simpleType>
                        <xs:restriction base="xs:string">
                            <xs:enumeration value="Principiante"/>
                            <xs:enumeration value="Intermedio"/>
                            <xs:enumeration value="Avanzado"/>
                        </xs:restriction>
                    </xs:simpleType>
                </xs:element>
                <xs:element name="duracionSemanas">
                    <xs:simpleType>
                        <xs:restriction base="xs:integer">
                            <xs:minInclusive value="1"/>
                            <xs:maxInclusive value="52"/>
                        </xs:restriction>
                    </xs:simpleType>
                </xs:element>
                <xs:element name="fechaCreacion" type="xs:date"/>
                <xs:element name="requiereEquipamiento" type="xs:boolean"/>
                <xs:element name="caloriasEstimadas" type="xs:integer" minOccurs="0"/>
                <xs:element name="autor" type="xs:string"/>
                <xs:element name="ejercicios">
                    <xs:complexType>
                        <xs:sequence>
                            <xs:element name="ejercicio" maxOccurs="unbounded">
                                <xs:complexType>
                                    <xs:sequence>
                                        <xs:element name="nombre" type="xs:string"/>
                                        <xs:element name="series" type="xs:positiveInteger"/>
                                        <xs:element name="repeticiones" type="xs:positiveInteger"/>
                                    </xs:sequence>
                                </xs:complexType>
                            </xs:element>
                        </xs:sequence>
                    </xs:complexType>
                </xs:element>                      
            </xs:sequence>
            <xs:attribute name="id" type="xs:string" use="required">
                <xs:simpleType>
                    <xs:restriction base="xs:string">
                        <xs:pattern value="FIT-[0-9]{4}"/>
                    </xs:restriction>
                </xs:simpleType>
            </xs:attribute>
        </xs:complexType>
    </xs:element>
</xs:schema>

#XML ejemplo
<?xml version="1.0" encoding="UTF-8"?>
<planesFitness id="FIT-1234">
    <titulo>Plan de Fuerza Total</titulo>
    <descripcion>Rutina intensiva orientada a la ganancia de masa muscular y fuerza base.</descripcion>
    <dificultad>Intermedio</dificultad>
    <duracionSemanas>12</duracionSemanas>
    <fechaCreacion>2026-10-17</fechaCreacion>
    <requiereEquipamiento>true</requiereEquipamiento>
    <caloriasEstimadas>450</caloriasEstimadas>
    <autor>Carlos Trainer</autor>
    <ejercicios>
        <ejercicio>
            <nombre>Sentadillas con barra</nombre>
            <series>4</series>
            <repeticiones>10</repeticiones>
        </ejercicio>
        <ejercicio>
            <nombre>Press de banca</nombre>
            <series>3</series>
            <repeticiones>12</repeticiones>
        </ejercicio>
    </ejercicios>
</planesFitness>




# JSON Schema
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
        "title": "PlanesFitness",
        "type": "object",
        "properties": {
            "id": {
                "type": "string",
                "pattern": "^FIT-[0-9]{4}$"
            },
            "titulo": {
                "type": "string"
            },
            "descripcion": {
                "type": "string"
            },
            "dificultad": {
                "type": "string",
                "enum": ["Principiante", "Intermedio", "Avanzado"]
            },
            "duracionSemanas": {
                "type": "integer",
                "minimum": 1,
                "maximum": 52
            },
            "fechaCreacion": {
                "type": "string",
                "format": "date"
            },
            "requiereEquipamiento": {
                "type": "boolean"
            },
            "caloriasEstimadas": {
                "type": "integer",
                "minimum": 0
            },
            "autor": {
                "type": "string"
            },
            "ejercicios": {
                "type": "array",
                "items": {
                    "type": "object",
                    "properties": {
                        "nombre": { "type": "string" },
                        "series": { "type": "integer", "minimum": 1 },
                        "repeticiones": { "type": "integer", "minimum": 1 }
                    },
                    "required": ["nombre", "series", "repeticiones"]
                }
            }
        },
    "required": ["id", "titulo", "dificultad", "duracionSemanas", "fechaCreacion", "requiereEquipamiento", "autor", "ejercicios"]
}



#JSON ejemplo
{
  "id": "FIT-1234",
  "titulo": "Plan de Fuerza Total",
  "descripcion": "Rutina intensiva orientada a la ganancia de masa muscular y fuerza base.",
  "dificultad": "Intermedio",
  "duracionSemanas": 12,
  "fechaCreacion": "2026-10-17",
  "requiereEquipamiento": true,
  "caloriasEstimadas": 450,
  "autor": "Carlos Trainer",
  "ejercicios": [
    {
      "nombre": "Sentadillas con barra",
      "series": 4,
      "repeticiones": 10
    },
    {
      "nombre": "Press de banca",
      "series": 3,
      "repeticiones": 12
    }
  ]
}
