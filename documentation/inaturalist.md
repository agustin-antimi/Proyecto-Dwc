# Ejericio 1A: Documentacion de informacion general.

## Nombre.
    iNaturalist Research-grade Observations

## Institucion Proveedora.
    iNaturalist

## Cantidad de registros.
    No especifica

## Cobertura geografica.
    <boundingCoordinates>
    <westBoundingCoordinate>0.0</westBoundingCoordinate>
    <eastBoundingCoordinate>-1.6763806343078613e-07</eastBoundingCoordinate>
    <northBoundingCoordinate>89.99999995809048</northBoundingCoordinate>
    <southBoundingCoordinate>-84.41305601969361</southBoundingCoordinate>

## Cobertura temporal.
    Desde 1768-09-17 hasta 2026-02-16

## Separador de campos.
    Para todos los archivos se utiliza: ","

## Encoding.
    Para todos los archivos se utiliza "UTF-8"

## Tipo de licencia.
    Creative Commons Attribution-NonCommercial License

## Frecuencia de actualizacion.
    Semanal

## Proposito del Dataset
    Que la gente pueda compartir información para ayudarse mutuamente a aprender acerca de la naturaleza. Es un website en que cada persona puede grabar sus observaciones sobre la vida natural. Pueden grabar sus observaciones con distintos propositos, desde proyectos sociales o escolares hasta por placer personal.


## Proposito de los archivos del dataset:

### Archvios descriptivos:

Estos archivos dan contexto e informacion relevante acerca de los datos.Especificando su estructura y reglas en las que se organiza. Estos archivos seran `eml.xml`, y `meta.xml`.
    
* El archivo `eml.xml` dara contexto al dataset, conteniendo los fines del mismo asi como su origen, actualizacion de datos, cobertura, etc

* Siendo que `meta.xml` posee los datos tecnicos de cada dataset definiendo, por ejemplo, los separadores que se utilizaran en cada uno, su encoding y campos

### Archivos de datos:

Estos seran los archvios que contendran los datos del dataset.

* `observations.csv` contiene toda la informacion (datos biológicos y geográficos) relativa a los registros de observaciones cargadas basadas en el DwC. Para cada observacion se poseen datos acerca de su Identificacion(IDs)-Taxonomia(Clasificacion)-Geografia(Ubicacion)-Temporalidad(Fechas)-Detalles Biologicos-Creditos.

* `media.csv` este archivo vincula archivos digitales, como fotos, audios o videos con las observaciones del archivo observations.csv.

* `dna_derived_data.csv` Se informo que debemos: ignorar el archivo "dna_derived_data.csv" de los datasets, ese archivo debería estar vacío pero por un error al limpiar los datos quedó con un contenido erróneo

# Ejercicio 1B: Documentación de atributos del dataset.

## Dataset: observations.csv:

### Atributos:

    * `index="0" - id`: identificador unico del registro.

    * `index="1" - http://rs.tdwg.org/dwc/terms/occurrenceID`: identificador unico del registro. En caso que no exista un identificador unico global se arma como una combinacion de otros identificadores en el registro. Ejemplo: '000866d2-c177-4648-a200-ead4007051b9'

    * `index="2" - http://rs.tdwg.org/dwc/terms/basisOfRecord`: especifica la naturaleza del registro. Ejemplo: 'MaterialEntity'-'PreservedSpecimen'-'FossilSpecimen'

    * `index="3" - http://purl.org/dc/terms/modified`: fecha en la que la fuente fue modificada

    * `index="4" - http://rs.tdwg.org/dwc/terms/institutionCode`: nombre de la institución que tiene en custodia la información del registro. Ejemplo: MVZ-FMNH-UCMP

    * `index="5" - http://rs.tdwg.org/dwc/terms/collectionCode`: nombre, acronimo, coden o dataser del que deriva el registro

    * `index="6" - http://rs.tdwg.org/dwc/terms/datasetName`: identifica el dataset del que deriva el registro. Ejemplo: Grinnell Resurvey Mammals

    * `index="7" - http://rs.tdwg.org/dwc/terms/informationWithheld`: informacion adicional existente pero que no fue compartida en el registro. Ejemplo: location information not given for endangered species

    * `index="8" - http://rs.tdwg.org/dwc/terms/catalogNumber`: identificador (preferentemente unico) del registro dentro del dataset o coleccion

    * `index="9" - http://purl.org/dc/terms/references`: direcciona a las referencias con que se contituye el dataset

    * `index="10" - http://rs.tdwg.org/dwc/terms/occurrenceRemarks`:comentarios o notas acerca del la ocurrencia. Ejemplo: found dead on road

    * `index="11" - http://rs.tdwg.org/dwc/terms/recordedBy`: lista con el nombre de la persona/grupos/organizaciones responsables por la grabacion de la ocurrencia. El colector principal debe ser listado primero. Ejemplo: José E. Crespo-Oliver P. Pearson | Anita K. Pearson

    * `index="12" - http://rs.tdwg.org/dwc/terms/recordedByID`: lista (concatenada y separada) del identificador unico para la persona, gente, grupo u organizacion responsable de la grabacion de la ocurrencia

    * `index="13" - http://rs.tdwg.org/dwc/terms/identifiedBy`: lista de los nombres de quienes asignaron el dwc:Taxon al sujeto. Ejemplo: James L. Patton| Theodore Pappenfuss | Robert Macey

    * `index="14" - http://rs.tdwg.org/dwc/terms/identifiedByID`: lista (concatenada y separada) del identificador unico para la persona, gente, grupo u organizacion responsable de la asignacion del dwc:Taxon al sujeto.

    * `index="15" - https://www.inaturalist.org/terminology/captive_cultivated`:La observación es del primer organismo que existe en el momento y lugar en el que fue observado porque humanos lo idearon para estar allí en ese lugar y momento.

    * `index="16" - http://rs.tdwg.org/dwc/terms/eventDate`: la fecha o intervalo de tiempo en que sucedio el evento. Ejemplo: 2009-02-20T08:40Z (20 February 2009 at or after 8:40am and before 8:41 UTC)

    * `index="17" - http://rs.tdwg.org/dwc/terms/eventTime`: la fecha o intervalo de tiempo en que sucedio el evento dwc. Ejemplo: 08:40:21Z (at or after 8:40:21am and before 8:41:22am UTC)

    * `index="18" - http://rs.tdwg.org/dwc/terms/verbatimEventDate`: representacion de la fecha del evento en formato verbatim. Ejemplo: spring 1910

    * `index="19" - http://rs.tdwg.org/dwc/terms/verbatimLocality`: la descripcion textual original del lugar. Ejemplo: 25 km NNE Bariloche por R. Nac. 237

    * `index="20" - http://rs.tdwg.org/dwc/terms/decimalLatitude`: la latitud geografica (en grados decimales, usando el sistema de referencia espacial determinado en el dwc:geodeticDatu). Los valores positivos son al norte del ecuador, los negativos indican al sur del mismo. Los valores validos se encuentran entre -90 y 90 inclusive. Ejemplo: -41.0983423

    * `index="21" - http://rs.tdwg.org/dwc/terms/decimalLongitude`: indica la longitud geografica (en grados decimales, usando el sistema de referencia espacial determinado en el dwc:geodeticDatu). Los valores positivos indican el este y los negativos el oeste. Los valores validos se encuentran entre -180 y 180 inclusive. Ejemplo: -121.1761111

    * `index="22" - http://rs.tdwg.org/dwc/terms/coordinateUncertaintyInMeters`: Es la distancia horizontal (en metros) desde las coordenadas dadas que define el circulo mas pequeño donde se encuentra la ubicacion completa. Si no se conoce o no aplica, se deja vacio. El valor 0 no es válido. Ejemplo: 30 (reasonable lower limit on or after 2000-05-01 of a GPS reading under good conditions if the actual precision was not recorded at the time)

    * `index="23" - http://rs.tdwg.org/dwc/terms/geodeticDatum`: sistema de referencia espacial (SRS) o el datum geodetico (como WGS84) en el que se basan las coordenadas de latitud y longitud informadas.

    * `index="24" - http://rs.tdwg.org/dwc/terms/countryCode`: codigo estandar (generalmente de dos letras, como AR para Argentina) que identifica al pais donde se encuentra la ubicacion.

    * `index="25" - http://rs.tdwg.org/dwc/terms/stateProvince`: nombre de la region administrativa que sigue al pais (provincia, estado, departamento o canton) donde se encuentra la ubicacion

    * `index="26" - http://rs.tdwg.org/dwc/terms/identificationID`: identificador unico (global o propio del conjunto de datos) para la identificacion, es decir, para el conjunto de informacion asociada a la asignacion de un nombre cientifico.

    * `index="27" - http://rs.tdwg.org/dwc/terms/dateIdentified`: fecha en la que se determino que el ejemplar o sujeto pertenece a ese taxonomia (Taxon) especifica.

    * `index="28" - http://rs.tdwg.org/dwc/terms/identificationRemarks`: comentarios o notas adicionales sobre la identificacion del ejemplar. Ejemplo: Distinguished between Anthus correndera and Anthus hellmayri based on the comparative lengths of the uñas.

    * `index="29" - http://rs.tdwg.org/dwc/terms/taxonID`: identificador unico (global o propio del conjunto de datos) para el conjunto de informacion que define al Taxon.

    * `index="30" - http://rs.tdwg.org/dwc/terms/scientificName`: nombre cientifico completo, incluyendo autor y fecha si se conocen. Debe ser el nivel taxonomico mas bajo que se pueda determinar y no debe incluir calificativos de identificacion. Ejemplo: Coleoptera (order)-Vespertilionidae (family)-Manis (genus) 

    * `index="31" - http://rs.tdwg.org/dwc/terms/taxonRank`: nivel taxonomico (como especie, genero o familia) que corresponde al nombre mas especifico indicado en el scientificName.

    * `index="32" - http://rs.tdwg.org/dwc/terms/kingdom`: nombre cientifico completo del reino en el cual esta clasificado el Taxon. Ejemplo: Animalia-Archaea-Bacteria

    * `index="33" - http://rs.tdwg.org/dwc/terms/phylum`: nombre cientifico completo del filo o division en el cual esta clasificado el Taxon. Ejemplo: Chordata (phylum)-Bryophyta (division)

    * `index="34" - http://rs.tdwg.org/dwc/terms/class`: nombre cientifico completo de la clase en la cual esta clasificado el Taxon. Ejemplo: Mammalia-Hepaticopsida

    * `index="35" - http://rs.tdwg.org/dwc/terms/order`: nombre cientifico completo del orden en el cual esta clasificado el Taxon. Ejemplo: Carnivora-Monocleales

    * `index="36" - http://rs.tdwg.org/dwc/terms/family`: nombre cientifico completo de la familia en la cual esta clasificado el Taxon. Ejemplo: Felidae-Monocleaceae

    * `index="37" - http://rs.tdwg.org/dwc/terms/genus`: nombre cientifico completo del genero en el cual esta clasificado el Taxon. Ejemplo: Puma-Monoclea

    * `index="38" - http://purl.org/dc/terms/license`: documento legal que otorga el permiso oficial para realizar alguna accion con el recurso. Se recomienda identificar el documento de licencia mediante una URI (enlace). Si no es posible, se puede usar un valor de texto que identifique claramente la licencia.

    * `index="39" - http://purl.org/dc/terms/rightsHolder`: persona o organizacion que posee o gestiona los derechos sobre el recurso.

    * `index="40" - http://xmlns.com/foaf/0.1/nick`: FOAF es un proyecto colaborativo para describir personas, sus actividades y sus relaciones con otros mediante la web.

    * `index="41" - http://rs.gbif.org/terms/1.0/publishingCountry`: codigo de 2 letras (ISO 3166) del pais al que pertenece la organizacion que publica el conjunto de datos.

    * `index="42" - http://rs.gbif.org/terms/1.0/projectId`: identificador que asocia un registro especifico con un proyecto determinado.

    * `index="43" - http://rs.tdwg.org/dwc/terms/sex`: sexo de los individuos biologicos representados en el registro de la ocurrencia.

    * `index="44" - http://rs.tdwg.org/dwc/terms/lifeStage`: etapa de vida o clase de edad del organismo al momento de registrar la ocurrencia (Occurrence). Ejemplo: larva-juvenile-adult

    * `index="45" - http://rs.tdwg.org/dwc/terms/reproductiveCondition`: estado reproductivo de los individuos biologicos al momento de registrar la ocurrencia. Ejemplo: 	
    non-reproductive-pregnant-in bloom

    * `index="46" - http://rs.tdwg.org/dwc/terms/vitality`: Es una indicacion de si el organismo estaba vivo o muerto al momento de la colecta u observacion. Ejemplo: 	
    alive-dead-mixedLot

    * `index="47" - http://rs.tdwg.org/dwc/terms/dynamicProperties`: lista de mediciones, hechos o caracteristicas adicionales sobre el registro. Sirve para incluir contenido estructurado que no tiene un campo especifico en el estandar. Ejemplo: {"heightInMeters":1.5}-{"targusLengthInMeters":0.014, "weightInGrams":120}

## Dataset: media.csv:

### Atributos:

    * `index="0" - id`: identificador unico del registro.

    * `index="1" - http://purl.org/dc/terms/type`: naturaleza o el género del recurso.

    * `index="2" - http://purl.org/dc/terms/format`: formato de archivo, el medio físico o las dimensiones del recurso.

    * `index="3" - http://purl.org/dc/terms/identifier`: referencia inequívoca al recurso dentro de un contexto determinado.

    * `index="4" - http://purl.org/dc/terms/references`: direcciona a las referencias con que se contituye el dataset.

    * `index="5" - http://purl.org/dc/terms/created`: fecha de creacion del recurso.

    * `index="6" - http://purl.org/dc/terms/creator`: entidad responsable de la creacion del recurso.

    * `index="7" - http://purl.org/dc/terms/publisher`: entidad responsable de hacer que el recurso se encuentre disponible.

    * `index="8" - http://purl.org/dc/terms/license`: documento legal que otorga el permiso oficial para realizar alguna acción o dar un uso determinado al recurso.

    * `index="9" - http://purl.org/dc/terms/rightsHolder`: persona u organización que posee o gestiona los derechos legales sobre el recurso.

    * `index="10" - http://rs.tdwg.org/dwc/terms/catalogNumber`: identificador (preferiblemente único) para el registro dentro del conjunto de datos o la colección.