insert into grados_cargos(grado_nivel,salario_bajo,salario_alto)
values('A',1000,2999);
insert into grados_cargos(grado_nivel,salario_bajo,salario_alto)
values('B',3000,5999);
insert into grados_cargos(grado_nivel,salario_bajo,salario_alto)
values('C',6000,9999);
insert into grados_cargos(grado_nivel,salario_bajo,salario_alto)
values('D',10000,14999);
insert into grados_cargos(grado_nivel,salario_bajo,salario_alto)
values('E',15000,24999);
insert into grados_cargos(grado_nivel,salario_bajo,salario_alto)
values('F',25000,40000);

insert into paises(pais_id,nombre_pais,region_id)
values('CA','Canada',2);
insert into paises(pais_id,nombre_pais,region_id)
values('DE','Germany',1);
insert into paises(pais_id,nombre_pais,region_id)
values('UK','United Kingdom',1);
insert into paises(pais_id,nombre_pais,region_id)
values('US','Estados Unidos de América',2);

insert into lugares(lugar_id,calle_numero,codigo_postal,ciudad,provincia,pais_id)
values(1400,'2014 Jabberwocky Rd','26192','Southlake','Texas','US');
insert into lugares(lugar_id,calle_numero,codigo_postal,ciudad,provincia,pais_id)
values(1500,'2011 Interiors Blvd','99236','South San Francisco','California','US');
insert into lugares(lugar_id,calle_numero,codigo_postal,ciudad,provincia,pais_id)
values(1700,'2004 Charade Rd','98199','Seattle','Washington','US');
insert into lugares(lugar_id,calle_numero,codigo_postal,ciudad,provincia,pais_id)
values(1800,'460 Bloor St. W.','ON M5S 1XB','Toronto','Ontario','CA');
insert into lugares(lugar_id,calle_numero,codigo_postal,ciudad,provincia,pais_id)
values(2500,'Magdalene CentreThe Oxford Science Park','OX9 9ZB','Oxford','Oxford','US');

insert into departamentos values(10,'Administracion',200,1700);
insert into departamentos values(20,'Marketing',201,1800);
insert into departamentos values(50,'Shipping',124,1500);
insert into departamentos values(60,'IT',103,1400);
insert into departamentos values(80,'Sales',149,2500);
insert into departamentos values(90,'Executive',100,1700);
insert into departamentos values(110,'Accouting',205,1700);
insert into departamentos values(190,'Contracting',206,1700);

insert into cargos values('AD_PRES','President',20000,40000);
insert into cargos values('AD_VP','Administration Vice President',15000,30000);
insert into cargos values('AD_ASST','Administration Assistant',3000,6000);
insert into cargos values('AC_MGR','Accouting Manager',8200,16000);
insert into cargos values('AC_ACCOUNT','Public Accountant',4200,9000);
insert into cargos values('SA_MAN','Sales Manager',10000,20000);
insert into cargos values('SA_REP','Sales Representative',6000,12000);
insert into cargos values('ST_MAN','Stock Manager',5500,8500);
insert into cargos values('ST_CLERK','Stock Clerk',2000,5000);
insert into cargos values('IT_PROG','Programmer',4000,10000);
insert into cargos values('MK_MAN','Marketing Manager',9000,15000);
insert into cargos values('MK_REP','Marketing Representative',4000,9000);

insert into empleados (empleado_id,nombre,apellido,email,fono,fecha_ing,cargo_id,salario,comision_porc,jefe_id,departamento_id) 
values(100,'Steven','King','SKING','515.123.4567',TO_DATE('17-JUN-1987','DD-MON-YYYY'),'AD_PRES',24000,NULL,NULL ,90);
insert into empleados (empleado_id,nombre,apellido,email,fono,fecha_ing,cargo_id,salario,comision_porc,jefe_id,departamento_id) 
values(101,'Neena','Kochhar','NKOCHHAR','515.123.4568',TO_DATE('21/SEP/1989','DD-MON-YYYY'),'AD_VP',17000,NULL,100 ,90);
insert into empleados (empleado_id,nombre,apellido,email,fono,fecha_ing,cargo_id,salario,comision_porc,jefe_id,departamento_id) 
values(102,'Lex','De Haan','LDEHAAN','515.123.4569',TO_DATE('13-JAN-1993','DD-MON-YYYY'),'AD_VP',17000,NULL,100 ,90);
insert into empleados (empleado_id,nombre,apellido,email,fono,fecha_ing,cargo_id,salario,comision_porc,jefe_id,departamento_id) 
values(103,'Alexander','Hunold','AHUNOLD','515.123.4567',TO_DATE('03-JAN-1990','DD-MON-YYYY'),'IT_PROG',9000,NULL,102 ,60);
insert into empleados (empleado_id,nombre,apellido,email,fono,fecha_ing,cargo_id,salario,comision_porc,jefe_id,departamento_id) 
values(104,'Bruce','Ernst','BERNST','590.423.4568',TO_DATE('21-MAY-1991','DD-MON-YYYY'),'IT_PROG',6000,NULL,103,60);
insert into empleados (empleado_id,nombre,apellido,email,fono,fecha_ing,cargo_id,salario,comision_porc,jefe_id,departamento_id) 
values(107,'Diana','Lorentz','DLORENTZ','590.423.5567',TO_DATE('07-FEB-1999','DD-MON-YYYY'),'IT_PROG',4200,NULL,103 ,60);
insert into empleados (empleado_id,nombre,apellido,email,fono,fecha_ing,cargo_id,salario,comision_porc,jefe_id,departamento_id) 
values(124,'Kevin','Mourgos','KMOURGOS','650.123.5234',TO_DATE('16-NOV-1999','DD-MON-YYYY'),'ST_MAN',5800,NULL,100 ,50);
insert into empleados (empleado_id,nombre,apellido,email,fono,fecha_ing,cargo_id,salario,comision_porc,jefe_id,departamento_id) 
values(141,'Trenna','Rajs','TRAJS','650.121.8009',TO_DATE('17-OCT-1995','DD-MON-YYYY'),'ST_CLERK',3500,NULL,124 ,50);
insert into empleados (empleado_id,nombre,apellido,email,fono,fecha_ing,cargo_id,salario,comision_porc,jefe_id,departamento_id) 
values(142,'Curtis','Davies','CDAVIES','650.121.2994',TO_DATE('29-JUN-1997','DD-MON-YYYY'),'ST_CLERK',3100,NULL,124 ,50);
insert into empleados (empleado_id,nombre,apellido,email,fono,fecha_ing,cargo_id,salario,comision_porc,jefe_id,departamento_id) 
values(143,'Randall','Matos','RMATOS','650.121.2874',TO_DATE('15-MAR-1998','DD-MON-YYYY'),'ST_CLERK',2600,NULL,124 ,50);
insert into empleados (empleado_id,nombre,apellido,email,fono,fecha_ing,cargo_id,salario,comision_porc,jefe_id,departamento_id) 
values(144,'Peter','Vargas','PVARGAS','650.121.2004',TO_DATE('09-JUL-1998','DD-MON-YYYY'),'ST_CLERK',2500,NULL,124 ,50);
insert into empleados (empleado_id,nombre,apellido,email,fono,fecha_ing,cargo_id,salario,comision_porc,jefe_id,departamento_id) 
values(149,'Eleni','Zlotkey','EZLOTKEY','011.44.1344.429018',TO_DATE('29-JAN-2000','DD-MON-YYYY'),'SA_MAN',10500,0.2,100 ,80);
insert into empleados (empleado_id,nombre,apellido,email,fono,fecha_ing,cargo_id,salario,comision_porc,jefe_id,departamento_id) 
values(174,'Ellen','Abel','EABEL','011.44.1644.429267',TO_DATE('11-MAY-1996','DD-MON-YYYY'),'SA_REP',11000,0.3,149 ,80);
insert into empleados (empleado_id,nombre,apellido,email,fono,fecha_ing,cargo_id,salario,comision_porc,jefe_id,departamento_id) 
values(176,'Jonathon','Taylor','JTAYLOR','011.44.1644.429265',TO_DATE('24-MAR-1998','DD-MON-YYYY'),'SA_REP',8600,0.2,149 ,80);
insert into empleados (empleado_id,nombre,apellido,email,fono,fecha_ing,cargo_id,salario,comision_porc,jefe_id,departamento_id) 
values(178,'Kimberely','Grant','KGRANT','011.44.1644.429263',TO_DATE('24-MAY-1999','DD-MON-YYYY'),'SA_REP',7000,0.15,149 ,NULL);
insert into empleados (empleado_id,nombre,apellido,email,fono,fecha_ing,cargo_id,salario,comision_porc,jefe_id,departamento_id) 
values(200,'Jennifer','Whalen','JWHALEN','515.123.4444',TO_DATE('17-SEP-1987','DD-MON-YYYY'),'AD_ASST',4400,NULL,101 ,10);
insert into empleados (empleado_id,nombre,apellido,email,fono,fecha_ing,cargo_id,salario,comision_porc,jefe_id,departamento_id) 
values(201,'Michael','Hartstein','MHARTSTE','515.123.5555',TO_DATE('17-FEB-1996','DD-MON-YYYY'),'MK_MAN',13000,NULL,100 ,20);
insert into empleados (empleado_id,nombre,apellido,email,fono,fecha_ing,cargo_id,salario,comision_porc,jefe_id,departamento_id) 
values(202,'Pat','Fay','PFAY','603.123.6666',TO_DATE('17-AUG-1997','DD-MON-YYYY'),'MK_REP',6000,NULL,201 ,20);
insert into empleados (empleado_id,nombre,apellido,email,fono,fecha_ing,cargo_id,salario,comision_porc,jefe_id,departamento_id) 
values(205,'Shelley','Higgins','SHIGGINS','515.123.8080',TO_DATE('07-JUN-1994','DD-MON-YYYY'),'AC_MGR',12000,NULL,101 ,110);
insert into empleados (empleado_id,nombre,apellido,email,fono,fecha_ing,cargo_id,salario,comision_porc,jefe_id,departamento_id) 
values(206,'William','Gietz','WGIETZ','515.123.8181',TO_DATE('07-JUN-1994','DD-MON-YYYY'),'AC_ACCOUNT',8300,NULL,205 ,110);
