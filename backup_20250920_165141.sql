-- MySQL dump 10.13  Distrib 5.5.8, for Win32 (x86)
--
-- Host: localhost    Database: empsys
-- ------------------------------------------------------
-- Server version	5.5.8-log

/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8 */;
/*!40103 SET @OLD_TIME_ZONE=@@TIME_ZONE */;
/*!40103 SET TIME_ZONE='+00:00' */;
/*!40014 SET @OLD_UNIQUE_CHECKS=@@UNIQUE_CHECKS, UNIQUE_CHECKS=0 */;
/*!40014 SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0 */;
/*!40101 SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_AUTO_VALUE_ON_ZERO' */;
/*!40111 SET @OLD_SQL_NOTES=@@SQL_NOTES, SQL_NOTES=0 */;

--
-- Current Database: `empsys`
--

/*!40000 DROP DATABASE IF EXISTS `empsys`*/;

CREATE DATABASE /*!32312 IF NOT EXISTS*/ `empsys` /*!40100 DEFAULT CHARACTER SET latin1 */;

USE `empsys`;

--
-- Table structure for table `departments`
--

DROP TABLE IF EXISTS `departments`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8 */;
CREATE TABLE `departments` (
  `dept_id` varchar(20) NOT NULL,
  `dept_name` varchar(50) DEFAULT NULL,
  `location` varchar(50) DEFAULT NULL,
  PRIMARY KEY (`dept_id`)
) ENGINE=InnoDB DEFAULT CHARSET=latin1;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `departments`
--

LOCK TABLES `departments` WRITE;
/*!40000 ALTER TABLE `departments` DISABLE KEYS */;
INSERT INTO `departments` VALUES ('D001','HR','New York'),('D002','Finance','Chicago'),('D003','IT','San Francisco'),('D004','Marketing','Los Angeles'),('D005','Operations','Dallas');
/*!40000 ALTER TABLE `departments` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `employees`
--

DROP TABLE IF EXISTS `employees`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8 */;
CREATE TABLE `employees` (
  `emp_id` varchar(20) NOT NULL,
  `first_name` varchar(50) DEFAULT NULL,
  `last_name` varchar(50) DEFAULT NULL,
  `dept_id` varchar(20) DEFAULT NULL,
  `email` varchar(100) DEFAULT NULL,
  `phone` varchar(10) DEFAULT NULL,
  `doj` date DEFAULT NULL,
  PRIMARY KEY (`emp_id`)
) ENGINE=InnoDB DEFAULT CHARSET=latin1;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `employees`
--

LOCK TABLES `employees` WRITE;
/*!40000 ALTER TABLE `employees` DISABLE KEYS */;
INSERT INTO `employees` VALUES ('E001','Jane','Smith','D002','jane.smith@example.com','1234567891','2019-03-01'),('E002','Jane','Smith','D002','jane.smith@example.com','1234567891','2019-03-22'),('E004','Emily','Davis','D004','emily.davis@example.com','1234567893','2018-10-05'),('E005','David','Wilson','D005','david.wilson@example.com','1234567894','2022-02-28'),('E006','Sophia','Taylor','D001','sophia.taylor@example.com','1234567895','2020-08-17'),('E007','Daniel','Anderson','D002','daniel.anderson@example.com','1234567896','2019-12-10'),('E008','Olivia','Thomas','D003','olivia.thomas@example.com','1234567897','2021-06-25'),('E009','James','Jackson','D004','james.jackson@example.com','1234567898','2018-11-30'),('E010','Isabella','White','D005','isabella.white@example.com','1234567899','2022-04-12'),('E011','Liam','Harris','D001','liam.harris@example.com','1111111111','2020-05-20'),('E012','Mia','Martin','D002','mia.martin@example.com','1111111112','2019-09-15'),('E013','Noah','Lee','D003','noah.lee@example.com','1111111113','2021-01-08'),('E014','Ava','Perez','D004','ava.perez@example.com','1111111114','2018-06-27'),('E015','Ethan','Thompson','D005','ethan.thompson@example.com','1111111115','2022-07-19'),('E016','ganesh','Manasali','D002','ganesh.mansali8@gmailcom','8050678465','2019-02-28'),('E017','Jane','Smith','D002','jane.smith@example.com','1234567891','2019-03-22'),('E018','James','Jackson','D004','james.jackson@example.com','1234567898','2018-11-30'),('E019','Isabella','White','D005','isabella.white@example.com','1234567899','2022-04-12'),('E020','Harish','Kulkarni','D005','isabella.white@example.com','9900266454','2022-04-12'),('E021','Harish','Kulkarni','D005','isabella.white@gmail.com','1234567899','2022-04-12'),('E027','Ganesh','Manasali','D001','ganesh.mansali8gmail','8050678465','2020-12-14'),('E028','Ganesh','Manasali','D001','ganesh.mansali@gmail.com','8050678465','2020-12-14'),('E029','Ganesh','Manasali','D001','ganesh.mansali@gmail.com','8050678465','2020-12-14'),('E030','Ganesh','Manasali','D001','ganesh.mansali@gmail.com','8050678465','2020-12-14'),('E031','Ganesh','Manasali','D001','ganesh.mansali@gmail.com','8050678465','2020-12-14');
/*!40000 ALTER TABLE `employees` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `loans`
--

DROP TABLE IF EXISTS `loans`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8 */;
CREATE TABLE `loans` (
  `loan_id` varchar(20) NOT NULL,
  `emp_id` varchar(20) DEFAULT NULL,
  `loan_amount` decimal(10,2) DEFAULT NULL,
  `duration` int(11) DEFAULT NULL,
  `balance` decimal(10,2) DEFAULT NULL,
  PRIMARY KEY (`loan_id`)
) ENGINE=InnoDB DEFAULT CHARSET=latin1;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `loans`
--

LOCK TABLES `loans` WRITE;
/*!40000 ALTER TABLE `loans` DISABLE KEYS */;
INSERT INTO `loans` VALUES ('L001','E001',10000.00,12,5000.00),('L002','E002',15000.00,24,12000.00),('L003','E003',20000.00,36,18000.00),('L004','E004',12000.00,18,8000.00),('L005','E005',16000.00,24,10000.00),('L006','E006',14000.00,20,9000.00),('L007','E007',13000.00,15,7000.00),('L008','E008',18000.00,30,15000.00),('L009','E009',11000.00,12,4000.00),('L010','E010',19000.00,36,16000.00),('L011','E011',10000.00,12,5000.00),('L012','E012',15000.00,24,12000.00),('L013','E013',20000.00,36,18000.00),('L014','E014',12000.00,18,8000.00),('L015','E015',16000.00,24,10000.00);
/*!40000 ALTER TABLE `loans` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `salaries`
--

DROP TABLE IF EXISTS `salaries`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8 */;
CREATE TABLE `salaries` (
  `salary_id` varchar(20) NOT NULL,
  `emp_id` varchar(20) DEFAULT NULL,
  `amount` decimal(10,2) DEFAULT NULL,
  PRIMARY KEY (`salary_id`)
) ENGINE=InnoDB DEFAULT CHARSET=latin1;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `salaries`
--

LOCK TABLES `salaries` WRITE;
/*!40000 ALTER TABLE `salaries` DISABLE KEYS */;
INSERT INTO `salaries` VALUES ('S001','E001',50000.00),('S002','E002',55000.00),('S003','E003',60000.00),('S004','E004',52000.00),('S005','E005',58000.00),('S006','E006',50000.00),('S007','E007',56000.00),('S008','E008',61000.00),('S009','E009',53000.00),('S010','E010',59000.00),('S011','E011',50000.00),('S012','E012',55000.00),('S013','E013',60000.00),('S014','E014',52000.00),('S015','E015',58000.00);
/*!40000 ALTER TABLE `salaries` ENABLE KEYS */;
UNLOCK TABLES;
/*!40103 SET TIME_ZONE=@OLD_TIME_ZONE */;

/*!40101 SET SQL_MODE=@OLD_SQL_MODE */;
/*!40014 SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS */;
/*!40014 SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS */;
/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
/*!40111 SET SQL_NOTES=@OLD_SQL_NOTES */;

-- Dump completed on 2025-09-20 16:51:41
