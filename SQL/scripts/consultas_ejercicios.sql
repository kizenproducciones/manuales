QUIZ 1
    SELECT *
    FROM empleados
    WHERE salario BETWEEN 10000 AND 20000;

    SELECT nombre 
    FROM empleados
    WHERE fecha_ing BETWEEN '01-jan-1980' AND '01-jan-2000';

    SELECT nombre, jefe_id
    FROM empleados
    WHERE jefe_id=100 OR jefe_id=101 or jefe_id = 201; 

    SELECT nombre, jefe_id
    FROM empleados
    WHERE jefe_id IN (100,101,201);

    SELECT apellido, jefe_id
    FROM empleados
    WHERE apellido LIKE 'S%';

    SELECT apellido, jefe_id
    FROM empleados
    WHERE jefe_id IS NULL;

    SELECT apellido, jefe_id
    FROM empleados
    WHERE jefe_id IS NOT NULL;

    SELECT empleado_id,apellido, cargo_id, salario
    FROM empleados 
    WHERE salario >=1000
    OR cargo_id LIKE '%MAN%';

    SELECT apellido, cargo_id
    FROM empleados 
    WHERE cargo_id NOT IN('IT_PROG','ST_CLERK','SA_REP');

    SELECT apellido, cargo_id, salario
    FROM empleados 
    WHERE cargo_id = 'SA_REP'
    OR cargo_id = 'AD_PRES'
    AND salario > 15000;

    SELECT apellido, cargo_id, salario
    FROM empleados 
    WHERE (cargo_id = 'SA_REP' OR cargo_id = 'AD_PRES')
    AND salario > 15000;

    SELECT apellido, cargo_id, departamento_id, fecha_ing
    FROM empleados 
    ORDER BY fecha_ing;

    SELECT apellido, cargo_id, departamento_id, fecha_ing
    FROM empleados 
    ORDER BY fecha_ing DESC;

    SELECT empleado_id, apellido, salario*12 anual 
    FROM empleados
    ORDER BY anual;

    SELECT apellido, departamento_id, salario
    FROM empleados
    ORDER BY departamento_id, salario DESC

QUIZ 2
    1
        Ejecute una consulta SQL que muestre el 
        apellido, nombre y departamento de todos aquellos empleados que ingresaron el 7 de junio de 1994.

        SELECT apellido,nombre,departamento_id
        FROM empleados
        WHERE fecha_ing = '07-jun-1994';
    2
        Ejecute una consulta que muestre el 
        apellido, nombre y salario de todos aquellos empleados que tengan un 
        sueldo mensual superior a US$ 16000.

        SELECT apellido, nombre, salario
        FROM empleados
        WHERE salario > 16000
    3
        Ejecute una consulta que muestre el 
        mail, fono, y cargo de todos aquellos empleados cuyo apellido sea Taylor.

        SELECT email,fono,cargo_id
        FROM empleados
        WHERE apellido='Taylor'

    4
        Ejecute una consulta que muestre el 
        nombre, apellido y salario de todos aquellos empleados 
        cuyo salario mensual esté entre 2500 y 3500.

        SELECT nombre,apellido,salario
        FROM empleados
        WHERE salario BETWEEN 2500 AND 3500

    5
        Ejecute una consulta que muestre el 
        nombre, apellido y salario 
        de todos los empleados cuyo sueldo 
        mensual sea 17000 o 6000 0 3500.

        SELECT nombre,apellido,salario
        FROM empleados 
        WHERE salario IN (17000,6000,3500)

    6
        Ejecute una consulta SQL que despliegue el 
        nombre y cargo_id de los empleados 
        que no tienen jefe.

        SELECT nombre,cargo_id
        FROM empleados 
        WHERE jefe_id IS NULL

    7
        Ejecute una consulta SQL que despliegue 
        apellido y cargo_id de aquellos empleados 
        cuyo cargo no sea IT_PROG, ST_CLERK, SA_REP.

        SELECT apellido, cargo_id
        FROM empleados
        WHERE cargo_id NOT IN ('IT_PROG', 'ST_CLERK', 'SA_REP')

    8
        Ejecute una consulta SQL que despliegue el 
        código de empleado, apellido y salario anual, 
        nombrando esta última columna como RENTA ANUAL 
        ordenado por dicha renta anual.

        SELECT empleado_id,apellido,(salario*12) "Renta Anual"
        FROM empleados
        ORDER BY "Renta Anual"

    9
        Ejecute una consulta SQL que despliegue el 
        apellido, código de departamento y salario 
        ordenado por departamento ( ascendente) y por salario ( descendente).

        SELECT apellido,departamento_id,salario
        FROM empleados
        ORDER BY departamento_id, salario DESC

    10
        Crear una consulta que despliegue el 
        apellido y salario de los empleados que 
        ganan mensualmente más de US$12000. 

        SELECT apellido,salario
        FROM empleados
        WHERE  salario > 12000

    11
        Crear una consulta que despliegue el 
        apellido, nombre y número de departamento 
        del empleado número 176.

        SELECT apellido,nombre, departamento_id
        FROM empleados
        WHERE empleado_id=176

    12
        Modifique la consulta del ejercicio 10. 
        para desplegar el apellido y salario de todos los empleados 
        cuyo salario no está en el rango de US$5000 y US$12000.

        SELECT apellido,salario
        FROM empleados
        WHERE  salario NOT IN (5000,12000)


    13
        Crear una consulta que despliegue 
        el apellido, código de cargo y fecha de ingreso de los empleados que 
        ingresaron entre el 20 de febrero de 1998 y el primero de mayo de 1998. 
        Ordene esta consulta en orden ascendente por fecha de ingreso.

        SELECT apellido, cargo_id, fecha_ing 
        FROM empleados
        WHERE fecha_ing BETWEEN TO_DATE('20-02-1998', 'DD-MM-YYYY') 
                            AND TO_DATE('01-05-1998', 'DD-MM-YYYY')
        ORDER BY fecha_ing ASC;
        
        HAY DIFERENCIAS ???
            SELECT apellido, cargo_id, fecha_ing 
            FROM empleados
            WHERE fecha_ing BETWEEN '20-feb-1980' AND '01-may-2000'
            ORDER BY fecha_ing ASC;
    14
        Crear una consulta que despliegue 
        el apellido y número de departamento de los empleados 
        del departamento 20 y 50 ordenados 
        alfabéticamente por apellido.

        SELECT apellido, departamento_id
        FROM empleados 
        WHERE departamento_id IN (20,50)
        ORDER BY apellido ASC
    15 
        Modifique el ejercicio 12. 
        para listar el apellido y salario de los empleados 
        que ganan entre US$5000 y US$ 12000 
        y que estén en el departamento 20 o 50. 
        Nombre las columnas como EMPLEADO y SALARIO MENSUAL respectivamente.

        SELECT apellido AS "EMPLEADO", salario AS "SALARIO MENSUAL"
        FROM empleados
        WHERE salario BETWEEN 5000 AND 12000
        AND departamento_id IN (20, 50);
    16 
        Ejecute una consulta que despliegue 
        el apellido y fecha de ingreso de todos los empleados 
        que ingresaron el año 1994.
        
        SELECT apellido, fecha_ing
        FROM empleados
        WHERE fecha_ing LIKE '%1994';

        SELECT apellido, fecha_ing
        FROM empleados
        WHERE EXTRACT(YEAR FROM fecha_ing) = 1994;

        SELECT apellido, fecha_ing
        FROM empleados
        WHERE fecha_ing BETWEEN TO_DATE('01-01-1994', 'DD-MM-YYYY') 
                        AND TO_DATE('31-12-1994', 'DD-MM-YYYY');

    17 
        Ejecute una consulta que muestre 
        el apellido, salario y porcentaje de comisión 
        de todos los empleados 
        que ganan comisión. 
        Ordene esta consulta en orden descendente 
        por salario y comisión.
        
        SELECT apellido, salario, comision_porc
        FROM empleados 
        WHERE comision_porc IS NOT NULL
        ORDER BY salario DESC, comision_porc DESC;

    18 Ejecute una consulta que muestre 
        el apellido de todos los empleados 
        cuyo apellido tenga la letra a en tercer lugar.

        SELECT apellido FROM empleados 
            WHERE apellido LIKE '__a%';
    19 
        Ejecute una consulta que muestre 
        el apellido de todos los empleados que 
        tengan una a y una e en sus apellidos.

        SELECT apellido FROM empleados 
            WHERE apellido LIKE '%a%' 
                AND apellido LIKE '%e%'
    20
        Ejecute na consulta que despliegue 
        el apellido, código del cargo y salario 
        cuyo cargo_id es SA_REP o ST_CLERK 
        y cuyos salarios no sean igual a 2500, 3500 o 7000.

        SELECT apellido, cargo_id, salario
        FROM empleados 
        WHERE cargo_id IN ('SA_REP', 'ST_CLERK') 
        AND salario NOT IN (2500, 3500, 7000);
    21 
        Modifique el ejercicio 15. 
        para desplegar el nombre, apellido, salario y porcentaje de comisión 
        de todos aquellos empleados 
        cuya comisión es del 20%.
        15 
            SELECT apellido AS "EMPLEADO", salario AS "SALARIO MENSUAL"
                FROM empleados
                WHERE salario BETWEEN 5000 AND 12000
                AND departamento_id IN (20, 50);
        
        SELECT nombre, apellido AS "EMPLEADO", salario AS "SALARIO MENSUAL", comision_porc AS "% COMISION"
                FROM empleados
                WHERE comision_porc=0.2





















