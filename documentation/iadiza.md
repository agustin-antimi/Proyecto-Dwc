# Ejercicio 1A: Documentacion de informacion general.

## Nombre.
Coleccion Ornitologica del IADIZA-CCT CONICET Mendoza: IADIZA-COI

## Institucion Proveedora.
GBIF Download Service

## Cantidad de registros.
2366.

## Cobertura geografica.
No especificada en la documentacion.

## Cobertura temporal.
No especificada en la documentacion.

## Separador de campos.
Para todos los archivos se utiliza el caracter "\t".

## Encoding.
Para todos los archivos se utiliza "UTF-8".

## Tipo de licencia.
http://creativecommons.org/licenses/by-nc/4.0/legalcode

## Proposito de los archivos.

### Archivos descriptivos:

Estos archivos dan contexto e informacion relevante acerca de los datos, especificando su estructura y las reglas en las que se organizan. Estos archivos seran `metadata.xml` y `meta.xml`.

* El archivo `metadata.xml` dara contexto al dataset, conteniendo los fines del mismo asi como su proposito.

* Mientras que `meta.xml` contendra los datos tecnicos del dataset, definiendo, por ejemplo, los separadores que se utilizaran en los archivos de datos.

### Archivos de datos:

Estos seran los archivos que contendran los datos del dataset.

* `occurrence.txt` Almacena cada observacion de forma individual, dando la informacion en columnas.

* `verbatim.txt` Almacena los datos crudos, sin ningun tipo de estandar.

### Archivos de extension:

Estos archivos almacenan informacion vinculada a los archivos de datos.

* `multimedia.txt` Vincula registros con archivos multimedia.

* `citations.txt` Indica como se debe citar el dataset de forma correcta en un informe o paper.

* `rights.txt` Especifica las licencias de uso.

# Ejercicio 1B: Documentación de atributos del dataset.

## Dataset: ocurrence.txt:

### Atributos:

    * `http://rs.tdwg.org/dwc/terms/geodeticDatum`: 

    * `http://rs.gbif.org/terms/1.0/gbifID`: Identificador numerico del dataset

    * `http://purl.org/dc/terms/accessRights`: Informacion de quien accedio al recurso
    o una indicacion de estado de seguridad.

    * `http://purl.org/dc/terms/bibliographicCitation`: Una refernecia biblografica

    * `http://purl.org/dc/terms/language`: Idioma del recurso.

    * `http://purl.org/dc/terms/license`: Licencia

    * `http://purl.org/dc/terms/modified`: Fecha en el que el recurso fue cambaido

    * `http://purl.org/dc/terms/publisher`: Entidad que lo publico

    * `http://purl.org/dc/terms/references`: Referencias

    * `http://purl.org/dc/terms/rightsHolder`: La entidad que tiene los derechos

    * `http://purl.org/dc/terms/type`: La naturaleza o genero del recurso

    * `http://rs.tdwg.org/dwc/terms/institutionID`: Identificador de la instituccion

    * `http://rs.tdwg.org/dwc/terms/collectionID`: Identificador de la collecion

    * `http://rs.tdwg.org/dwc/terms/datasetID`: Identificador del dataset

    * `http://rs.tdwg.org/dwc/terms/institutionCode`: Codigo de la institucion

    * `http://rs.tdwg.org/dwc/terms/collectionCode`: Codigo del dataset

    * `http://rs.tdwg.org/dwc/terms/datasetName`: Nombre del dataset

    * `http://rs.tdwg.org/dwc/terms/ownerInstitutionCode`: Codigo del dueño de la institucion

    * `http://rs.tdwg.org/dwc/terms/basisOfRecord`: La naturaleza espesifica del registro

    * `http://rs.tdwg.org/dwc/terms/informationWithheld`: Informacion adicinal

    * `http://rs.tdwg.org/dwc/terms/dataGeneralizations`: Ocultamiento de datos sensibles.

    * `http://rs.tdwg.org/dwc/terms/dynamicProperties`: Propiedades adicionales (JSON/clave-valor).

    * `http://rs.tdwg.org/dwc/terms/occurrenceID`: ID unico del registro de presencia.

    * `http://rs.tdwg.org/dwc/terms/catalogNumber`: Numero de catalogo institucional.

    * `http://rs.tdwg.org/dwc/terms/recordNumber`: Numero asignado por el recolector en campo.

    * `http://rs.tdwg.org/dwc/terms/recordedBy`: Persona que recolecto u observo.

    * `http://rs.tdwg.org/dwc/terms/recordedByID`: ID (ej. ORCID) del recolector.

    * `http://rs.tdwg.org/dwc/terms/individualCount`: Cantidad exacta de individuos.

    * `http://rs.tdwg.org/dwc/terms/organismQuantity`: Cantidad del organismo (ej. biomasa).

    * `http://rs.tdwg.org/dwc/terms/organismQuantityType`: Unidad de la cantidad anterior.

    * `http://rs.tdwg.org/dwc/terms/sex`: Sexo del organismo.

    * `http://rs.tdwg.org/dwc/terms/lifeStage`: Etapa de vida (ej. adulto, larva).

    * `http://rs.tdwg.org/dwc/terms/reproductiveCondition`: Estado reproductivo.

    * `http://rs.tdwg.org/dwc/terms/caste`: Casta (ej. obrera, reina).

    * `http://rs.tdwg.org/dwc/terms/behavior`: Comportamiento observado.

    * `http://rs.tdwg.org/dwc/terms/vitality`: Estado vital (vivo, muerto).

    * `http://rs.tdwg.org/dwc/terms/establishmentMeans`: Origen de la poblacion (nativa, exotica).

    * `http://rs.tdwg.org/dwc/terms/degreeOfEstablishment`: Nivel de naturalizacion.

    * `http://rs.tdwg.org/dwc/terms/pathway`: Via de introduccion de especie exotica.

    * `http://rs.tdwg.org/dwc/terms/georeferenceVerificationStatus`: Estado de revision de coordenadas.

    * `http://rs.tdwg.org/dwc/terms/occurrenceStatus`: Presencia o ausencia del organismo.

    * `http://rs.tdwg.org/dwc/terms/preparations`: Metodo de preservacion del especimen.

    * `http://rs.tdwg.org/dwc/terms/disposition`: Estado actual del especimen (en coleccion, perdido).

    * `http://rs.tdwg.org/dwc/terms/associatedOccurrences`: IDs de otros registros relacionados.

    * `http://rs.tdwg.org/dwc/terms/associatedReferences`: Referencias bibliograficas del registro.

    * `http://rs.tdwg.org/dwc/terms/associatedSequences`: IDs de secuencias geneticas (ej. GenBank).

    * `http://rs.tdwg.org/dwc/terms/associatedTaxa`: Taxones que interactuan (ej. hospedador).

    * `http://rs.tdwg.org/dwc/terms/otherCatalogNumbers`: Numeros de catalogo historicos.

    * `http://rs.tdwg.org/dwc/terms/occurrenceRemarks`: Comentarios sobre el registro.

    * `http://rs.tdwg.org/dwc/terms/organismID`: ID unico del animal/planta individual.

    * `http://rs.tdwg.org/dwc/terms/organismName`: Nombre coloquial del individuo.

    * `http://rs.tdwg.org/dwc/terms/organismScope`: Categoria del organismo (clon, colonia).

    * `http://rs.tdwg.org/dwc/terms/associatedOrganisms`: IDs de otros individuos interactuando.

    * `http://rs.tdwg.org/dwc/terms/previousIdentifications`: Historial de identificaciones previas.

    * `http://rs.tdwg.org/dwc/terms/organismRemarks`: Comentarios sobre el individuo.

    * `http://rs.tdwg.org/dwc/terms/materialEntityID`: ID del objeto fisico o muestra.

    * `http://rs.tdwg.org/dwc/terms/materialEntityRemarks`: Notas sobre la entidad material.

    * `http://rs.tdwg.org/dwc/terms/verbatimLabel`: Transcripcion exacta de la etiqueta.

    * `http://rs.tdwg.org/dwc/terms/materialSampleID`: ID de la sub-muestra fisica.

    * `http://rs.tdwg.org/dwc/terms/eventID`: ID unico del evento de muestreo.

    * `http://rs.tdwg.org/dwc/terms/parentEventID`: ID del evento principal (ej. expedicion).

    * `http://rs.tdwg.org/dwc/terms/eventType`: Tipo de evento (censo, transecto).

    * `http://rs.tdwg.org/dwc/terms/fieldNumber`: Codigo de campo del evento.

    * `http://rs.tdwg.org/dwc/terms/eventDate`: Fecha del evento (ISO 8601).

    * `http://rs.tdwg.org/dwc/terms/eventTime`: Hora del evento.

    * `http://rs.tdwg.org/dwc/terms/startDayOfYear`: Dia de inicio (1-366).

    * `http://rs.tdwg.org/dwc/terms/endDayOfYear`: Dia de fin (1-366).

    * `http://rs.tdwg.org/dwc/terms/year`: Anio cronologico.

    * `http://rs.tdwg.org/dwc/terms/month`: Mes (1-12).

    * `http://rs.tdwg.org/dwc/terms/day`: Dia (1-31).

    * `http://rs.tdwg.org/dwc/terms/verbatimEventDate`: Fecha escrita literalmente.

    * `http://rs.tdwg.org/dwc/terms/habitat`: Ecosistema o ambiente.

    * `http://rs.tdwg.org/dwc/terms/samplingProtocol`: Metodo o instrumento de muestreo.

    * `http://rs.tdwg.org/dwc/terms/sampleSizeValue`: Valor numerico del tamano de muestra.

    * `http://rs.tdwg.org/dwc/terms/sampleSizeUnit`: Unidad del tamano de muestra (ej. m2).

    * `http://rs.tdwg.org/dwc/terms/samplingEffort`: Esfuerzo de muestreo invertido.

    * `http://rs.tdwg.org/dwc/terms/fieldNotes`: Notas de campo.

    * `http://rs.tdwg.org/dwc/terms/eventRemarks`: Comentarios del evento.

    * `http://rs.tdwg.org/dwc/terms/locationID`: ID del sitio o poligono.

    * `http://rs.tdwg.org/dwc/terms/higherGeographyID`: ID de la region mayor.

    * `http://rs.tdwg.org/dwc/terms/higherGeography`: Jerarquia geografica mayor.

    * `http://rs.tdwg.org/dwc/terms/continent`: Continente.

    * `http://rs.tdwg.org/dwc/terms/waterBody`: Cuerpo de agua.

    * `http://rs.tdwg.org/dwc/terms/islandGroup`: Archipielago.

    * `http://rs.tdwg.org/dwc/terms/island`: Isla.

    * `http://rs.tdwg.org/dwc/terms/countryCode`: Codigo del pais (ISO 2 letras).

    * `http://rs.tdwg.org/dwc/terms/stateProvince`: Estado o provincia.

    * `http://rs.tdwg.org/dwc/terms/county`: Condado o municipio.

    * `http://rs.tdwg.org/dwc/terms/municipality`: Ciudad o limite urbano.

    * `http://rs.tdwg.org/dwc/terms/locality`: Localidad descriptiva.

    * `http://rs.tdwg.org/dwc/terms/verbatimLocality`: Localidad escrita literalmente.

    * `http://rs.tdwg.org/dwc/terms/verbatimElevation`: Altitud original literal.

    * `http://rs.tdwg.org/dwc/terms/verticalDatum`: Referencia de nivel de altitud.

    * `http://rs.tdwg.org/dwc/terms/verbatimDepth`: Profundidad original literal.

    * `http://rs.tdwg.org/dwc/terms/minimumDistanceAboveSurfaceInMeters`: Altura minima sobre el suelo.

    * `http://rs.tdwg.org/dwc/terms/maximumDistanceAboveSurfaceInMeters`: Altura maxima sobre el suelo.

    * `http://rs.tdwg.org/dwc/terms/locationAccordingTo`: Fuente que define la localidad.

    * `http://rs.tdwg.org/dwc/terms/locationRemarks`: Comentarios para hallar el sitio.

    * `http://rs.tdwg.org/dwc/terms/decimalLatitude`: Latitud decimal (WGS84).

    * `http://rs.tdwg.org/dwc/terms/decimalLongitude`: Longitud decimal (WGS84).

    * `http://rs.tdwg.org/dwc/terms/coordinateUncertaintyInMeters`: Incertidumbre de coordenada (metros).

    * `http://rs.tdwg.org/dwc/terms/coordinatePrecision`: Precision decimal del instrumento.

    * `http://rs.tdwg.org/dwc/terms/pointRadiusSpatialFit`: Ajuste espacial del punto.

    * `http://rs.tdwg.org/dwc/terms/verbatimCoordinateSystem`: Sistema de coordenadas literal.

    * `http://rs.tdwg.org/dwc/terms/verbatimSRS`: Sistema de referencia espacial original.

    * `http://rs.tdwg.org/dwc/terms/footprintWKT`: Geometria WKT del lugar.

    * `http://rs.tdwg.org/dwc/terms/footprintSRS`: Sistema de referencia de footprintWKT.

    * `http://rs.tdwg.org/dwc/terms/footprintSpatialFit`: Precision de la representacion WKT.

    * `http://rs.tdwg.org/dwc/terms/georeferencedBy`: Persona que georreferencio.

    * `http://rs.tdwg.org/dwc/terms/georeferencedDate`: Fecha de georreferenciacion.

    * `http://rs.tdwg.org/dwc/terms/georeferenceProtocol`: Protocolo para obtener coordenadas.

    * `http://rs.tdwg.org/dwc/terms/georeferenceSources`: Fuentes para obtener coordenadas.

    * `http://rs.tdwg.org/dwc/terms/georeferenceRemarks`: Notas sobre georreferenciacion.

    * `http://rs.tdwg.org/dwc/terms/geologicalContextID`: ID del contexto estratigrafico.

    * `http://rs.tdwg.org/dwc/terms/earliestEonOrLowestEonothem`: Limite geologico mas antiguo (Eon).

    * `http://rs.tdwg.org/dwc/terms/latestEonOrHighestEonothem`: Limite geologico mas reciente (Eon).

    * `http://rs.tdwg.org/dwc/terms/earliestEraOrLowestErathem`: Limite geologico mas antiguo (Era).

    * `http://rs.tdwg.org/dwc/terms/latestEraOrHighestErathem`: Limite geologico mas reciente (Era).

    * `http://rs.tdwg.org/dwc/terms/earliestPeriodOrLowestSystem`: Limite geologico mas antiguo (Periodo).

    * `http://rs.tdwg.org/dwc/terms/latestPeriodOrHighestSystem`: Limite geologico mas reciente (Periodo).

    * `http://rs.tdwg.org/dwc/terms/earliestEpochOrLowestSeries`: Limite geologico mas antiguo (Epoca).

    * `http://rs.tdwg.org/dwc/terms/latestEpochOrHighestSeries`: Limite geologico mas reciente (Epoca).

    * `http://rs.tdwg.org/dwc/terms/earliestAgeOrLowestStage`: Limite geologico mas antiguo (Edad).

    * `http://rs.tdwg.org/dwc/terms/latestAgeOrHighestStage`: Limite geologico mas reciente (Edad).

    * `http://rs.tdwg.org/dwc/terms/lowestBiostratigraphicZone`: Biozona mas antigua.

    * `http://rs.tdwg.org/dwc/terms/highestBiostratigraphicZone`: Biozona mas reciente.

    * `http://rs.tdwg.org/dwc/terms/lithostratigraphicTerms`: Terminos litoestratigraficos.

    * `http://rs.tdwg.org/dwc/terms/group`: Grupo de formaciones rocosas.

    * `http://rs.tdwg.org/dwc/terms/formation`: Formacion geologica.

    * `http://rs.tdwg.org/dwc/terms/member`: Miembro de la formacion.

    * `http://rs.tdwg.org/dwc/terms/bed`: Estrato o capa fisica.

    * `http://rs.tdwg.org/dwc/terms/identificationID`: ID del registro de identificacion.

    * `http://rs.tdwg.org/dwc/terms/verbatimIdentification`: Identificacion original literal.

    * `http://rs.tdwg.org/dwc/terms/identificationQualifier`: Calificador de duda (ej. cf., aff.).

    * `http://rs.tdwg.org/dwc/terms/typeStatus`: Estatus de especimen Tipo (ej. Holotipo).

    * `http://rs.tdwg.org/dwc/terms/identifiedBy`: Experto que identifico.

    * `http://rs.tdwg.org/dwc/terms/identifiedByID`: ID del experto que identifico.

    * `http://rs.tdwg.org/dwc/terms/dateIdentified`: Fecha de identificacion.

    * `http://rs.tdwg.org/dwc/terms/identificationReferences`: Bibliografia usada para identificar.

    * `http://rs.tdwg.org/dwc/terms/identificationVerificationStatus`: Estado de verificacion de la identificacion.

    * `http://rs.tdwg.org/dwc/terms/identificationRemarks`: Comentarios sobre la identificacion.

    * `http://rs.tdwg.org/dwc/terms/taxonID`: ID principal del concepto del taxon.

    * `http://rs.tdwg.org/dwc/terms/scientificNameID`: ID global del nombre cientifico.

    * `http://rs.tdwg.org/dwc/terms/acceptedNameUsageID`: ID del taxon valido actual.

    * `http://rs.tdwg.org/dwc/terms/parentNameUsageID`: ID del taxon superior (ej. genero).

    * `http://rs.tdwg.org/dwc/terms/originalNameUsageID`: ID del basionimo original.

    * `http://rs.tdwg.org/dwc/terms/nameAccordingToID`: ID del concepto taxonomico usado.

    * `http://rs.tdwg.org/dwc/terms/namePublishedInID`: ID de la publicacion original.

    * `http://rs.tdwg.org/dwc/terms/taxonConceptID`: ID del concepto biologico del taxon.

    * `http://rs.tdwg.org/dwc/terms/scientificName`: Nombre cientifico completo.

    * `http://rs.tdwg.org/dwc/terms/acceptedNameUsage`: Nombre cientifico validado actual.

    * `http://rs.tdwg.org/dwc/terms/parentNameUsage`: Nombre del taxon superior.

    * `http://rs.tdwg.org/dwc/terms/originalNameUsage`: Nombre original (basionimo).

    * `http://rs.tdwg.org/dwc/terms/nameAccordingTo`: Cita de la obra taxonomica de referencia.

    * `http://rs.tdwg.org/dwc/terms/namePublishedIn`: Cita de la publicacion original del nombre.

    * `http://rs.tdwg.org/dwc/terms/namePublishedInYear`: Anio de publicacion original.

    * `http://rs.tdwg.org/dwc/terms/higherClassification`: Jerarquia taxonomica superior completa.

    * `http://rs.tdwg.org/dwc/terms/kingdom`: Reino.

    * `http://rs.tdwg.org/dwc/terms/phylum`: Filo.

    * `http://rs.tdwg.org/dwc/terms/class`: Clase.

    * `http://rs.tdwg.org/dwc/terms/order`: Orden.

    * `http://rs.tdwg.org/dwc/terms/superfamily`: Superfamilia.

    * `http://rs.tdwg.org/dwc/terms/family`: Familia.

    * `http://rs.tdwg.org/dwc/terms/subfamily`: Subfamilia.

    * `http://rs.tdwg.org/dwc/terms/tribe`: Tribu.

    * `http://rs.tdwg.org/dwc/terms/subtribe`: Subtribu.

    * `http://rs.tdwg.org/dwc/terms/genus`: Genero.

    * `http://rs.tdwg.org/dwc/terms/genericName`: Nombre del genero.

    * `http://rs.tdwg.org/dwc/terms/subgenus`: Subgenero.

    * `http://rs.tdwg.org/dwc/terms/infragenericEpithet`: Epiteto infragenerico.

    * `http://rs.tdwg.org/dwc/terms/specificEpithet`: Epiteto especifico.

    * `http://rs.tdwg.org/dwc/terms/infraspecificEpithet`: Epiteto infraespecifico.

    * `http://rs.tdwg.org/dwc/terms/cultivarEpithet`: Nombre del cultivar (plantas).

    * `http://rs.tdwg.org/dwc/terms/taxonRank`: Nivel taxonomico (ej. especie, familia).

    * `http://rs.tdwg.org/dwc/terms/verbatimTaxonRank`: Nivel taxonomico original literal.

    * `http://rs.tdwg.org/dwc/terms/vernacularName`: Nombre comun.

    * `http://rs.tdwg.org/dwc/terms/nomenclaturalCode`: Codigo de nomenclatura (ICZN, ICN).

    * `http://rs.tdwg.org/dwc/terms/taxonomicStatus`: Situacion taxonomica (valido, sinonimo).

    * `http://rs.tdwg.org/dwc/terms/nomenclaturalStatus`: Estado legal nomenclatural.

    * `http://rs.tdwg.org/dwc/terms/taxonRemarks`: Notas taxonomicas.

    * `http://rs.gbif.org/terms/1.0/datasetKey`: ID de GBIF del conjunto de datos.

    * `http://rs.gbif.org/terms/1.0/publishingCountry`: Pais de la organizacion publicadora.

    * `http://rs.gbif.org/terms/1.0/lastInterpreted`: Ultima interpretacion de GBIF.

    * `http://rs.gbif.org/terms/1.0/elevation`: Elevacion estandarizada por GBIF.

    * `http://rs.gbif.org/terms/1.0/elevationAccuracy`: Precision de la elevacion en metros.

    * `http://rs.gbif.org/terms/1.0/depth`: Profundidad estandarizada por GBIF.

    * `http://rs.gbif.org/terms/1.0/depthAccuracy`: Precision de la profundidad en metros.

    * `http://rs.gbif.org/terms/1.0/distanceFromCentroidInMeters`: Distancia al centroide administrativo.

    * `http://rs.gbif.org/terms/1.0/issue`: Banderas o errores detectados por GBIF.

    * `http://rs.gbif.org/terms/1.0/taxonomicIssue`: Errores taxonomicos detectados.

    * `http://rs.gbif.org/terms/1.0/nonTaxonomicIssue`: Errores no taxonomicos detectados.

    * `http://rs.gbif.org/terms/1.0/mediaType`: Tipo de archivo multimedia adjunto.

    * `http://rs.gbif.org/terms/1.0/hasCoordinate`: Tiene coordenadas (Booleano).

    * `http://rs.gbif.org/terms/1.0/hasGeospatialIssues`: Tiene problemas espaciales (Booleano).

    * `http://rs.gbif.org/terms/1.0/taxonKey`: ID taxonomico principal de GBIF.

    * `http://rs.gbif.org/terms/1.0/acceptedTaxonKey`: ID del taxon aceptado en GBIF.

    * `http://rs.gbif.org/terms/1.0/kingdomKey`: ID de GBIF para el Reino.

    * `http://rs.gbif.org/terms/1.0/phylumKey`: ID de GBIF para el Filo.

    * `http://rs.gbif.org/terms/1.0/classKey`: ID de GBIF para la Clase.

    * `http://rs.gbif.org/terms/1.0/orderKey`: ID de GBIF para el Orden.

    * `http://rs.gbif.org/terms/1.0/superfamilyKey`: ID de GBIF para la Superfamilia.

    * `http://rs.gbif.org/terms/1.0/familyKey`: ID de GBIF para la Familia.

    * `http://rs.gbif.org/terms/1.0/subfamilyKey`: ID de GBIF para la Subfamilia.

    * `http://rs.gbif.org/terms/1.0/tribeKey`: ID de GBIF para la Tribu.

    * `http://rs.gbif.org/terms/1.0/subtribeKey`: ID de GBIF para la Subtribu.

    * `http://rs.gbif.org/terms/1.0/genusKey`: ID de GBIF para el Genero.

    * `http://rs.gbif.org/terms/1.0/subgenusKey`: ID de GBIF para el Subgenero.

    * `http://rs.gbif.org/terms/1.0/speciesKey`: ID de GBIF para la Especie.

    * `http://rs.gbif.org/terms/1.0/species`: Nombre binomial estandarizado por GBIF.

    * `http://rs.gbif.org/terms/1.0/acceptedScientificName`: Nombre aceptado final por GBIF.

    * `http://rs.gbif.org/terms/1.0/verbatimScientificName`: Nombre original enviado a GBIF.

    * `http://rs.gbif.org/terms/1.0/typifiedName`: Nombre original del material tipo.

    * `http://rs.gbif.org/terms/1.0/protocol`: Protocolo usado para enviar datos a GBIF.

    * `http://rs.gbif.org/terms/1.0/lastParsed`: Ultima extraccion de datos por GBIF.

    * `http://rs.gbif.org/terms/1.0/lastCrawled`: Ultimo rastreo del servidor por GBIF.

    * `http://rs.gbif.org/terms/1.0/isInvasive`: Especie invasora (Booleano).

    * `http://rs.gbif.org/terms/1.0/repatriated`: Dato repatriado (Booleano).

    * `http://rs.gbif.org/terms/1.0/relativeOrganismQuantity`: Cantidad normalizada segun protocolo.

    * `http://rs.gbif.org/terms/1.0/projectId`: ID del proyecto en GBIF.

    * `http://rs.gbif.org/terms/1.0/isSequenced`: Vinculado a secuencias de ADN (Booleano).

    * `http://rs.gbif.org/terms/1.0/gbifRegion`: Macro-region geopolitica de GBIF.

    * `http://rs.gbif.org/terms/1.0/publishedByGbifRegion`: Region GBIF publicadora.

    * `http://rs.gbif.org/terms/gadm/3.0/level0Gid`: ID GADM pais.

    * `http://rs.gbif.org/terms/gadm/3.0/level0Name`: Nombre GADM pais.

    * `http://rs.gbif.org/terms/gadm/3.0/level1Gid`: ID GADM estado/provincia.

    * `http://rs.gbif.org/terms/gadm/3.0/level1Name`: Nombre GADM estado/provincia.

    * `http://rs.gbif.org/terms/gadm/3.0/level2Gid`: ID GADM municipio/condado.

    * `http://rs.gbif.org/terms/gadm/3.0/level2Name`: Nombre GADM municipio/condado.

    * `http://rs.gbif.org/terms/gadm/3.0/level3Gid`: ID GADM subdivision menor.

    * `http://rs.gbif.org/terms/gadm/3.0/level3Name`: Nombre GADM subdivision menor.

    * `http://iucn.org/terms/iucnRedListCategory`: Categoria de peligro Lista Roja IUCN.