create table poblacion(
  id integer PRIMARY KEY AUTOINCREMENT,
  nombre varchar (50) not null,
  municipio varchar(50) not null
);

create table oficina(
  id integer PRIMARY KEY AUTOINCREMENT,
  nombre varchar(30) not null,
  es_central boolean not null,
  direccion varchar (30) not null,
  celular varchar(10) not null,
  telefono varchar(15),
  poblacion_id integer not null,
  foreign key(poblacion_id) references poblacion(id)
);

create table secretaria(
  id integer PRIMARY KEY AUTOINCREMENT,
  nombres varchar (35) not null,
  apellidos varchar (35) not null,
  carnet varchar (15) not null,
  celular varchar(10) not null
);

create table socio(
  id integer PRIMARY KEY AUTOINCREMENT,
  nombres varchar (35) not null,
  apellidos varchar (35) not null,
  carnet varchar (15) not null,
  brebeth varchar(20) not null,
  celular varchar(10) not null
);

create table movil(
  id integer PRIMARY KEY AUTOINCREMENT,
  interno varchar (3) not null,
  marca varchar (30) not null,
  placa varchar (10) not null,
  color varchar (20) not null,
  socio_id integer not null,
  foreign key (socio_id) references socio(id)
);

create table estante(
  id integer PRIMARY KEY AUTOINCREMENT,
  nombre varchar (25) null,
  oficina_id integer not null,
  foreign key(oficina_id) references oficina(id)
);

create table casillero(
  id integer PRIMARY KEY AUTOINCREMENT,
  nombre varchar (15) not null,
  estado varchar (1) not null,
  estante_id integer not null,
  foreign key (estante_id) references estante(id)
);

create table guia(
  id integer PRIMARY KEY AUTOINCREMENT,
  fecha date not null,
  remitente varchar (75) not null,
  remitente_celular varchar(10),
  recibe varchar (75) not null,
  recibe_direccion varchar (100),
  recibe_celular varchar(10),
  precio integer not null,
  descripcion varchar (150) not null,
  tipo_fragil varchar (1) not null,
  hora time not null,
  estado varchar (1) not null,
  estado_pago varchar(1) not null,
  movil_id integer not null,
  oficina_id integer not null,
  oficina_destino_id integer,
  secretaria_id integer not null,
  poblacion_origen_id integer,
  poblacion_destino_id integer,
  casillero_origen_id integer,
  casillero_destino_id integer,
  foreign key (movil_id) references movil(id),
  foreign key (oficina_id) references oficina(id),
  foreign key (oficina_destino_id) references oficina(id),
  foreign key (secretaria_id) references secretaria(id),
  foreign key (poblacion_origen_id) references poblacion(id),
  foreign key (poblacion_destino_id) references poblacion(id),
  foreign key (casillero_origen_id) references casillero(id),
  foreign key (casillero_destino_id) references casillero(id)
);

create table planilla(
  id integer PRIMARY KEY AUTOINCREMENT,
  nombre varchar (75) not null,
  carnet varchar(10) not null,
  fecha date not null,
  hora time not null,
  guia_id integer not null,
  foreign key (guia_id) references guia(id)
);