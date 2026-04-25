# Ejericio 1A: Documentacion de informacion general.

## Nombre.
    Xeno-canto - Bird sounds from around the world

## Institucion Proveedora.
    Xeno-canto Foundation for Nature Sounds

## Cantidad de registros.
    13471

## Cobertura geografica.
    Global

## Cobertura temporal.
    Desde 1900 hasta la actualidad

## Separador de campos.
     Para todos los archivos se utiliza: ","

## Encoding.
    Para todos los archivos se utiliza "UTF-8"

## Tipo de licencia.
    Creative Commons Attribution Non Commercial (CC-BY-NC) 4.0 License

## Frecuencia de actualizacion.
    No especificada en el archivo eml.xml

## Proposito del Dataset
    Este dataset contiene registros de sonidos de aves recopilados a traves de la plataforma Xeno-canto.
    Xeno-canto es una base de datos online donde una comunidad internacional de usuarios comparte grabaciones de sonidos de fauna silvestre.
    El sitio fue lanzado en 2005 y originalmente se enfocaba en aves neotropicales, pero actualmente tiene alcance global.
    El dataset publicado en GBIF es un subconjunto de la coleccion total, ya que solo incluye registros cuyos autores permitieron compartir sus metadatos.

## Proposito de los archivos del dataset:

### Archivos descriptivos:

    Estos archivos dan contexto e informacion relevante acerca de los datos.
    Especificando su estructura y reglas en las que se organiza. Estos archivos 
    seran `eml.xml`, y `meta.xml`.
    
    * El archivo `eml.xml` dara contexto al dataset, conteniendo los fines
    del mismo asi como su origen, actualizacion de datos, cobertura, etc.

    * El archivo `meta.xml` contiene los datos tecnicos del dataset, definiendo
    el separador de campos, encoding, estructura de archivos y columnas.

### Archivos de datos:

    Estos seran los archivos que contendran los datos del dataset.

    * `occurrence.txt` --> Contiene los registros principales del dataset, incluyendo informacion sobre cada grabacion.

### Archivos de extension:

    Estos archivos almacenan informacion adicional vinculada a los registros.

    * `multimedia.txt` --> Relaciona los registros con archivos multimedia asociados (por ejemplo, audio).

## Ejercicio 1B: Documentación de atributos del dataset.

### Dataset: occurrence.txt

### Atributos:

* `id`: Identificador interno del registro dentro del dataset.  
  Ejemplo: `999540@XC`

* `occurrenceID`: Identificador único de la ocurrencia. En ausencia de un identificador único global persistente, se crea uno a partir de una combinación de identificadores del registro que logre que el dwc:occurrenceID sea globalmente único.  
  http://rs.tdwg.org/dwc/terms/occurrenceID  
  Ejemplo: `https://data.biodiversitydata.nl/xeno-canto/observation/XC999540`

* `catalogNumber`: Código o número de catálogo asignado al registro, utilizado para facilitar la ordenación numérica y la búsqueda por rangos.  
  http://rs.tdwg.org/dwc/terms/catalogNumber  
  Ejemplo: `XC999540`

* `basisOfRecord`: Tipo de registro biológico.  
  http://rs.tdwg.org/dwc/terms/basisOfRecord  
  Ejemplo: `HumanObservation`

* `collectionCode`: Código de la colección o conjunto al que pertenece el registro. El nombre, acrónimo, código o sigla que identifica la colección o el conjunto de datos del que se derivó el registro.  
  http://rs.tdwg.org/dwc/terms/collectionCode  
  Ejemplo: `Wildlife sounds - Birds`

* `dynamicProperties`: Una lista de mediciones, datos, características o afirmaciones adicionales sobre el registro. Su propósito es proporcionar un mecanismo para la estructuración del contenido.  
  http://rs.tdwg.org/dwc/terms/dynamicProperties  
  Ejemplo: `{"recordingDevice":"Audiornis 014 & Zoom 4Hn","microphone":"Zoom 4Hn"}`

* `otherCatalogNumbers`: Una lista (concatenada y separada) de números de catálogo completos anteriores o alternativos u otros identificadores utilizados por humanos para la misma dwc:Occurrence, ya sea en el conjunto de datos o colección actual o en cualquier otro.  
  http://rs.tdwg.org/dwc/terms/otherCatalogNumbers  
  Ejemplo: `0` (valor utilizado como placeholder en el dataset)

* `genus`: El nombre científico completo del género en el que se clasifica el dwc:Taxon.  
  http://rs.tdwg.org/dwc/terms/genus  
  Ejemplo: `Elaenia`

* `specificEpithet`: Epíteto específico de la especie.  
  http://rs.tdwg.org/dwc/terms/specificEpithet  
  Ejemplo: `chilensis`

* `infraspecificEpithet`: El nombre del epíteto infraespecífico más bajo o terminal del dwc:scientificName, excluyendo cualquier designación de rango.  
  http://rs.tdwg.org/dwc/terms/infraspecificEpithet  
  Ejemplo: `australis`

* `scientificName`: Nombre científico completo del organismo registrado.  
  http://rs.tdwg.org/dwc/terms/scientificName  
  Ejemplo: `Elaenia chilensis`

* `taxonRank`: Rango taxonómico del registro.  
  http://rs.tdwg.org/dwc/terms/taxonRank  
  Ejemplo: `species`

* `kingdom`: Reino biológico al que pertenece el organismo.  
  http://rs.tdwg.org/dwc/terms/kingdom  
  Ejemplo: `Animalia`

* `family`: El nombre científico completo de la Familia taxonómica del organismo.  
  http://rs.tdwg.org/dwc/terms/family  
  Ejemplo: `Tyrannidae`

* `higherClassification`: Una lista (concatenada y separada) de nombres de taxones que terminan en el rango inmediatamente superior al dwc:Taxon referenciado.  
  http://rs.tdwg.org/dwc/terms/higherClassification  
  Ejemplo: `Animalia|PASSERIFORMES|Tyrannidae`

* `nomenclaturalCode`: Código de nomenclatura utilizado para el taxón.  
  http://rs.tdwg.org/dwc/terms/nomenclaturalCode  
  Ejemplo: `ICZN`

* `identificationRemarks`: Observaciones adicionales sobre la identificación taxonómica.  
  http://rs.tdwg.org/dwc/terms/identificationRemarks  
  Ejemplo: `Distinguished between Anthus correndera and Anthus hellmayri based on the comparative lengths of the uñas.` (comentario de identificación del autor)

* `vernacularName`: Nombre común de la especie.  
  http://rs.tdwg.org/dwc/terms/vernacularName  
  Ejemplo: `Chilean Elaenia`

* `longitudeDecimal`: Longitud geográfica en grados decimales.  
  http://rs.tdwg.org/dwc/terms/decimalLongitude  
  Ejemplo: `-60.6486`

* `latitudeDecimal`: Latitud geográfica en grados decimales.  
  http://rs.tdwg.org/dwc/terms/decimalLatitude  
  Ejemplo: `-32.8606`

* `geodeticDatum`: El elipsoide, datum geodésico o sistema de referencia espacial (SRS) sobre el cual se basan las coordenadas geográficas.  
  http://rs.tdwg.org/dwc/terms/geodeticDatum  
  Ejemplo: `WGS84`

* `country`: País en el que se realizó el registro.  
  http://rs.tdwg.org/dwc/terms/country  
  Ejemplo: `Argentina`

* `locality`: Localidad específica donde se registró la observación o grabación.  
  http://rs.tdwg.org/dwc/terms/locality  
  Ejemplo: `Victoria, Entre Ríos`

* `verbatimElevation`: Elevación del sitio expresada de forma textual.  
  http://rs.tdwg.org/dwc/terms/verbatimElevation  
  Ejemplo: `10 m`

* `recordedBy`: Persona que realizó la observación o grabación.  
  http://rs.tdwg.org/dwc/terms/recordedBy  
  Ejemplo: `Franco Vushurovich`

* `eventDate`: Fecha en la que ocurrió el evento de observación o grabación.  
  http://rs.tdwg.org/dwc/terms/eventDate  
  Ejemplo: `2025-05-03`

* `eventTime`: El tiempo o intervalo durante el cual ocurrió el evento.  
  http://rs.tdwg.org/dwc/terms/eventTime  
  Ejemplo: `11:22`

* `verbatimEventDate`: La representación original textual de la información de fecha y hora para un evento.  
  http://rs.tdwg.org/dwc/terms/verbatimEventDate  
  Ejemplo: `2025-05-03`

* `fieldNotes`: Notas de campo asociadas al registro.  
  http://rs.tdwg.org/dwc/terms/fieldNotes  
  Ejemplo: `Vocalizando a baja altura en el denso albardón...`

* `behavior`: Comportamiento observado del organismo.  
  http://rs.tdwg.org/dwc/terms/behavior  
  Ejemplo: `call`

* `sex`: Sexo del organismo, si fue identificado.  
  http://rs.tdwg.org/dwc/terms/sex  
  Ejemplo: `undetermined`

* `lifeStage`: Etapa de vida del organismo.  
  http://rs.tdwg.org/dwc/terms/lifeStage  
  Ejemplo: `uncertain`

* `preparations`: Información sobre la preparación o condición del registro.  
  http://rs.tdwg.org/dwc/terms/preparations  
  Ejemplo: `in the hand`

* `references`: Enlace o referencia externa asociada al registro.  
  http://purl.org/dc/terms/references  
  Ejemplo: `https://data.biodiversitydata.nl/xeno-canto/observation/XC999540`

* `associatedTaxa`: Taxones asociados al registro.  
  http://rs.tdwg.org/dwc/terms/associatedTaxa  
  Ejemplo: `Vanellus chilensis|Phacellodomus ruber|Agelaioides badius`

* `rightsHolder`: Persona o entidad titular de los derechos del registro.  
  http://purl.org/dc/terms/rightsHolder  
  Ejemplo: `Franco Vushurovich`

* `license`: Licencia de uso del registro.  
  http://purl.org/dc/terms/license  
  Ejemplo: `CC BY-NC`