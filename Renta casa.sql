create database RENTACAR;
use RENTACAR;

create table if not exists CLIENTE(
id_cliente int auto_increment primary key,
ced_cliente VARCHAR(15),
nom_cliente VARCHAR(40),
ape_cliente VARCHAR(40),
sex_cliente VARCHAR(10),
dir_cliente VARCHAR(40),
tel_cliente VARCHAR(10),
cor_cliente VARCHAR(40),
fec_nac_client DATE
);
insert into cliente (ced_cliente ,nom_cliente ,ape_cliente , sex_cliente , dir_cliente , tel_cliente , cor_cliente,fec_nac_client) VALUES
('1150238374','ANTHONY JOSE','OJEDA LUDEÑA','M','EPOCA','0969373955', 'aojeda@ladolorosa-loja.edu.ec','2008-11-18');

insert into cliente (ced_cliente ,nom_cliente ,ape_cliente , sex_cliente , dir_cliente , tel_cliente , cor_cliente,fec_nac_client) VALUES
('1105453794','DANIEL SEBASTIAN','REATEGUI VELEZ','M','DANIEL ALVAREZ','0985520176', 'dsreategui@ladolorosa-loja.edu.ec','2009-02-11');
create table if not exists auto (
id_auto int auto_increment primary key,
cod_auto varchar(10),
mat_auto varchar (20) NOT NULL,
des_auto text(20),
mar_auto varchar (15),
tip_auto varchar (15),
mod_auto varchar (20),
col1_auto varchar (15),
col2_auto varchar (15),
numpas_auto int (2),
a_auto varchar(4),
comb_auto varchar(10)
);
use RENTACAR;


INSERT INTO Auto (cod_auto, mat_auto, des_auto, mar_auto, tip_auto, mod_auto,
 col1_auto, col2_auto, numpas_auto, a_auto, comb_auto)
VALUES ('AUCH01', 'LBC7789', 'auto deportivo, asientos forrados en cuero', 'CHEVROLET',
 'auto', 'Chevrolet rodeo V6', 'azul marino', 'azul rey', 5, '2020', 'gasolina');
 
INSERT INTO Auto (cod_auto, mat_auto, des_auto, mar_auto, tip_auto, mod_auto,
 col1_auto, col2_auto, numpas_auto, a_auto, comb_auto)
VALUES ('AUCH02', 'ABE2023', 'auto deportivo, 4 asientos y 1 asiento para bebé', 'CHEVROLET',
 'auto', 'Chevrolet Aveo Sport', 'rojo', 'dorado', 5, '2023', 'gasolina');

INSERT INTO Auto (cod_auto, mat_auto, des_auto, mar_auto, tip_auto, mod_auto,
 col1_auto, col2_auto, numpas_auto, a_auto, comb_auto)
VALUES ('AUCH03', 'LCA2967', 'auto confortable para viaje ', 'Volkswagen',
 'auto', 'VirtusComfortline', 'blanco', '', 5, '2024', 'gasolina');

INSERT INTO Auto (cod_auto, mat_auto, des_auto, mar_auto, tip_auto, mod_auto,
 col1_auto, col2_auto, numpas_auto, a_auto, comb_auto)
VALUES ('AUCH04', 'PJD5623', 'auto para pruebas de pits ', 'Volkswagen',
 'auto', 'Polo Sport', 'verde', '', 2, '2001', 'gasolina');
 
select ced_cliente, nom_cliente, ape_cliente from Cliente;
select mat_auto, mar_auto, mod_auto from Auto;
select mat_auto, mod_auto, a_auto from Auto where mar_auto='CHEVROLET';

 
create table if not exists registro_alq(
id_auto int auto_increment primary key,
cod_alq varchar(10),
ced_cliente VARCHAR(20),
cod_auto varchar(10),
mat_auto varchar (20) NOT NULL,
obsr_auto varchar(50),
des_alq VARCHAR(50),
comb_auto varchar(10),
fec_alq varchar(15),
kil_auto VARCHAR(15)
);

INSERT INTO registro_alq(cod_auto, cod_alq, ced_cliente, mat_auto, obsr_auto,  des_alq, fec_alq, kil_auto)VALUES 
("AUCH01", "26112001", "1105699282", "LAA021", "Buen estado", "VIAJE_IDA Y VUELTA Cuenca" "GASOLINA COMPLETA", "13/01/2026", "10km recorridos");

use RENTACAR;