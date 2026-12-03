-- phpMyAdmin SQL Dump
-- version 5.2.1
-- https://www.phpmyadmin.net/
--
-- Servidor: localhost
-- Tiempo de generación: 29-11-2026 a las 02:21:26
-- Versión del servidor: 8.0.46
-- Versión de PHP: 7.4.9

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Base de datos: `partzone`
--

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `autoparte`
--

CREATE TABLE `autoparte` (
  `id_autoparte` int NOT NULL,
  `id_tipo` int NOT NULL,
  `nombre` varchar(150) COLLATE utf8mb4_spanish_ci NOT NULL,
  `marca` varchar(150) COLLATE utf8mb4_spanish_ci NOT NULL,
  `descripcion` varchar(300) COLLATE utf8mb4_spanish_ci NOT NULL,
  `precio` float NOT NULL,
  `stock` int NOT NULL,
  `imagen` varchar(255) COLLATE utf8mb4_spanish_ci NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_spanish_ci;

--
-- Volcado de datos para la tabla `autoparte`
--

INSERT INTO `autoparte` (`id_autoparte`, `id_tipo`, `nombre`, `marca`, `descripcion`, `precio`, `stock`, `imagen`) VALUES
(1, 1, 'Tornillo cabeza ovalada Phillips', 'Radec', 'Tornillo cabeza ovalada Phillips 1/4 x 1 in acero zincado', 8.5, 400, 'TORN_OVAL_PHIL.jpg'),
(2, 1, 'Tornillo cabeza hexagonal', 'Radec', 'Tornillo hexagonal 3/8 x 1 1/2 in grado 5', 12.9, 350, 'TORN_HEXAGONAL.jpg'),
(3, 1, 'Tornillo cabeza plana Phillips', 'Radec', 'Tornillo cabeza plana Phillips 10-24 x 3/4 in', 6.75, 500, 'TORN_PLANA_PHIL.jpg'),
(4, 1, 'Tuerca hexagonal', 'Radec', 'Tuerca hexagonal 3/8 in acero zincado', 4.2, 600, 'TUERCA_HEX.jpg'),
(5, 1, 'Rondana plana', 'Radec', 'Rondana plana 5/16 in acero inoxidable', 2.1, 800, 'RONDANA_PLANA.jpg'),
(6, 1, 'Rondana de presion', 'Radec', 'Rondana de presion 3/8 in uso automotriz', 2.6, 750, 'RONDANA_PRESION.jpg'),
(7, 1, 'Birlo de rueda', 'Moog', 'Birlo de rueda 1/2 x 2 in rosca fina', 35, 180, 'BIRLO_RUEDA.jpg'),
(8, 1, 'Clip de sujecion para facia', 'Dorman', 'Clip plastico de sujecion para facia y molduras', 5.8, 420, 'CLIP_FACIA.jpg'),
(9, 1, 'Remache plastico', 'Dorman', 'Remache plastico para cubierta de motor 8 mm', 3.4, 550, 'REMACHE_PLASTICO.jpg'),
(10, 1, 'Perno de ancla', 'Radec', 'Perno con rosca estandar para cubeta de suspension', 28.5, 150, 'PERNO_ANCLA.jpg'),
(11, 2, 'Balata delantera ceramica', 'Bendix', 'Juego de balatas delanteras ceramicas bajo ruido', 389, 60, 'BALATA_DEL_CER.jpg'),
(12, 2, 'Balata trasera semimetalica', 'Wagner', 'Juego de balatas traseras semimetalicas', 325, 55, 'BALATA_TRAS_SEMI.jpg'),
(13, 2, 'Disco de freno ventilado', 'Brembo', 'Disco de freno ventilado delantero 280 mm', 780, 40, 'DISCO_FRENO_VENT.jpg'),
(14, 2, 'Tambor de freno trasero', 'Raybestos', 'Tambor de freno trasero de hierro fundido', 640, 25, 'TAMBOR_FRENO.jpg'),
(15, 2, 'Liquido de frenos DOT 4', 'Prestone', 'Liquido de frenos DOT 4 envase de 500 ml', 95, 120, 'LIQ_FRENOS_DOT4.jpg'),
(16, 2, 'Cilindro de rueda', 'ACDelco', 'Cilindro de rueda trasero 3/4 in', 210, 30, 'CILINDRO_RUEDA.jpg'),
(17, 3, 'Filtro de aceite', 'Fram', 'Filtro de aceite roscado para motor 4 cilindros', 118, 200, 'FILTRO_ACEITE.jpg'),
(18, 3, 'Filtro de aire de motor', 'Mann', 'Filtro de aire rectangular de alta eficiencia', 165, 110, 'FILTRO_AIRE.jpg'),
(19, 3, 'Filtro de combustible', 'Bosch', 'Filtro de combustible en linea para gasolina', 142, 90, 'FILTRO_COMBUST.jpg'),
(20, 3, 'Filtro de cabina', 'Wix', 'Filtro de cabina con carbon activado', 175, 85, 'FILTRO_CABINA.jpg'),
(21, 4, 'Bujia de iridio', 'NGK', 'Bujia de iridio de larga duracion 0.8 mm', 145, 160, 'BUJIA_IRIDIO.jpg'),
(22, 4, 'Bujia de platino', 'Denso', 'Bujia de platino punta fina', 98, 170, 'BUJIA_PLATINO.jpg'),
(23, 4, 'Cable de bujia', 'Champion', 'Juego de cables de bujia silicon 8 mm', 420, 45, 'CABLES_BUJIA.jpg'),
(24, 4, 'Bobina de encendido', 'Standard', 'Bobina de encendido individual', 560, 50, 'BOBINA_ENCENDIDO.jpg'),
(25, 4, 'Distribuidor electronico', 'Delphi', 'Distribuidor electronico con modulo integrado', 1350, 12, 'DISTRIB_ELECTR.jpg'),
(26, 5, 'Amortiguador delantero', 'Monroe', 'Amortiguador delantero de gas presurizado', 890, 35, 'AMORT_DELANTERO.jpg'),
(27, 5, 'Amortiguador trasero', 'KYB', 'Amortiguador trasero hidraulico', 740, 38, 'AMORT_TRASERO.jpg'),
(28, 5, 'Rotula inferior', 'Moog', 'Rotula inferior de suspension con graseras', 320, 70, 'ROTULA_INFERIOR.jpg'),
(29, 5, 'Terminal de direccion', 'TRW', 'Terminal exterior de direccion', 285, 65, 'TERMINAL_DIREC.jpg'),
(30, 5, 'Buje de barra estabilizadora', 'Febi', 'Buje de goma para barra estabilizadora', 78, 130, 'BUJE_ESTABILIZ.jpg'),
(31, 5, 'Resorte helicoidal', 'Eibach', 'Resorte helicoidal delantero de suspension', 610, 20, 'RESORTE_HELICOID.jpg'),
(32, 6, 'Bateria 12V 45Ah', 'LTH', 'Bateria libre de mantenimiento 12V 45Ah', 1450, 28, 'BATERIA_12V.jpg'),
(33, 6, 'Alternador 90A', 'Valeo', 'Alternador remanufacturado 90 amperes', 2150, 10, 'ALTERNADOR_90A.jpg'),
(34, 6, 'Motor de arranque', 'Bosch', 'Motor de arranque 12V 1.4 kW', 1980, 12, 'MOTOR_ARRANQUE.jpg'),
(35, 6, 'Foco H4 halogeno', 'Philips', 'Foco halogeno H4 60/55W', 89, 200, 'FOCO_H4.jpg'),
(36, 6, 'Fusible de cuchilla', 'Littelfuse', 'Surtido de fusibles de cuchilla 10 a 30A', 75, 150, 'FUSIBLE_CUCHILLA.jpg'),
(37, 6, 'Relevador 12V 40A', 'Hella', 'Relevador automotriz 12V 40A 4 terminales', 65, 140, 'RELEVADOR_12V.jpg'),
(38, 7, 'Banda de accesorios', 'Gates', 'Banda poli-V de accesorios 6 canales', 235, 75, 'BANDA_ACCESORIOS.jpg'),
(39, 7, 'Banda de distribucion', 'Dayco', 'Banda de distribucion dentada reforzada', 410, 40, 'BANDA_DISTRIB.jpg'),
(40, 7, 'Bomba de agua', 'Airtex', 'Bomba de agua con empaque incluido', 520, 32, 'BOMBA_AGUA.jpg'),
(41, 7, 'Termostato', 'Stant', 'Termostato 82 C con sello', 115, 95, 'TERMOSTATO.jpg'),
(42, 7, 'Junta de cabeza', 'Victor Reinz', 'Junta de cabeza multicapa de acero', 980, 15, 'JUNTA_CABEZA.jpg'),
(43, 7, 'Radiador de aluminio', 'Spectra', 'Radiador de aluminio con tanques plasticos', 2350, 8, 'RADIADOR_ALUM.jpg'),
(44, 8, 'Aceite sintetico 5W-30', 'Mobil 1', 'Aceite sintetico 5W-30 envase de 1 litro', 185, 220, 'ACEITE_5W30.jpg'),
(45, 8, 'Aceite multigrado 20W-50', 'Castrol', 'Aceite mineral 20W-50 envase de 1 litro', 98, 260, 'ACEITE_20W50.jpg'),
(46, 8, 'Anticongelante 50/50', 'Prestone', 'Anticongelante refrigerante 50/50 de 1 galon', 210, 90, 'ANTICONGELANTE.jpg'),
(47, 8, 'Grasa multiuso', 'Valvoline', 'Grasa multiuso para chasis cartucho 400 g', 89, 110, 'GRASA_MULTIUSO.jpg'),
(48, 8, 'Sellador de silicon negro', 'Permatex', 'Sellador de silicon alta temperatura tubo 85 g', 135, 100, 'SELLADOR_SILICON.jpg'),
(49, 8, 'Limpiador de inyectores', 'STP', 'Limpiador de inyectores 354 ml', 119, 130, 'LIMP_INYECTORES.jpg'),
(50, 2, 'Manguera flexible de freno', 'Dorman', 'Manguera flexible de freno delantera con conexiones', 156, 48, 'MANGUERA_FRENO.jpg');

--
-- Índices para tablas volcadas
--

--
-- Indices de la tabla `autoparte`
--
ALTER TABLE `autoparte`
  ADD PRIMARY KEY (`id_autoparte`),
  ADD KEY `id_tipo` (`id_tipo`);

--
-- AUTO_INCREMENT de las tablas volcadas
--

--
-- AUTO_INCREMENT de la tabla `autoparte`
--
ALTER TABLE `autoparte`
  MODIFY `id_autoparte` int NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=51;
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
