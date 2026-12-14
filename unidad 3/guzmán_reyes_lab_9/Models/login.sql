create database if not exists login_system_db;
use login_system_db;

create table if not exists users (
    id_user int auto_increment primary key,
    username varchar(50) not null unique,
    password varchar(256) not null,
    nombre varchar(50) not null
);

create table if not exists products (
    id_product int auto_increment primary key,
    nombre varchar(100) not null,
    precio decimal(10,2) not null,
    stock int not null
);

insert into users (username, password, nombre) values ('admin', 'admin!123', 'Super Admin');
