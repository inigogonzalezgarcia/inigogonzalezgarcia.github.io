"""Data of error-codes.html: error codes and event IDs that the guides explain, each with its meaning, the first thing to do and its guide.

build.py fails if a guide does not name the code in both languages, so this list never sends a reader to a guide that does not cover it.
Row: (code, other ways to write it, meaning es, meaning en, start es, start en, start of the guide's slug)."""

WU = "windows-11-actualizaciones-que-fallan"
W3 = "intune-error-0x80070643"
AU = "auditoria-avanzada-por-gpo"
AD = "active-directory-comprobar-la-salud"
DEL = "active-directory-delegar-permisos"
TR = "active-directory-relacion-de-confianza"
SRV = "windows-server-instalar-rol"
PL = "windows-server-actualizaciones-planificadas"
GM = "windows-server-cuentas-de-servicio-gmsa"
OUT = "outlook-pide-la-contrasena"
ASR = "defender-antivirus-y-reglas-asr"
TS = "powershell-scripts-en-produccion"
PW = "windows-update-error-0x8007027f"

GROUPS = [
("windows-update", "Windows Update", "Windows Update", "Códigos que aparecen en el historial de actualizaciones.", "Codes shown in the update history.", [
 ("0x800F081F", "CBS_E_SOURCE_MISSING", "Faltan los archivos de origen de un componente.", "The source files of a component are missing.", "DISM /RestoreHealth, con un origen si hace falta.", "DISM /RestoreHealth, with a source if needed.", WU),
 ("0x800F0831", "CBS_E_STORE_CORRUPTION", "Falta el manifiesto de un paquete anterior.", "The manifest of an earlier package is missing.", "DISM y, si no basta, el paquete del Catálogo.", "DISM and, if that is not enough, the Catalog package.", WU),
 ("0x800F0922", "CBS_E_INSTALLERS_FAILED", "Ha fallado un instalador durante la actualización.", "An installer failed during the update.", "Conexión con los servidores (VPN, proxy) y espacio en la partición de sistema.", "Connection to the servers (VPN, proxy) and space on the system partition.", WU),
 ("0x80073712", "ERROR_SXS_COMPONENT_STORE_CORRUPT", "El almacén de componentes está dañado.", "The component store is corrupt.", "DISM /RestoreHealth.", "DISM /RestoreHealth.", WU),
 ("0x80070002", "ERROR_FILE_NOT_FOUND", "Falta un archivo, a menudo por una descarga a medias.", "A file is missing, often from a half-finished download.", "Reiniciar los componentes de Windows Update.", "Reset the Windows Update components.", WU),
 ("0x80070070", "ERROR_DISK_FULL", "No hay espacio en el disco.", "There is no disk space.", "Liberar espacio y reintentar.", "Free up space and retry.", WU),
 ("0x8024402C", "WU_E_PT_WINHTTP_NAME_NOT_RESOLVED", "No se resuelve el nombre del servidor de actualizaciones.", "The update server's name does not resolve.", "DNS y proxy del equipo.", "The device's DNS and proxy.", WU),
 ("0x80244017", "WU_E_PT_HTTP_STATUS_DENIED · 401", "El servidor de actualizaciones pide credenciales y rechaza el análisis.", "The update server asks for credentials and rejects the scan.", "Autenticación en el proxy y permisos de IIS en el WSUS.", "Proxy authentication and the IIS permissions on the WSUS server.", "mecm-sccm-desplegar-parches"),
 ("0x80244018", "WU_E_PT_HTTP_STATUS_FORBIDDEN · 403", "El proxy o el servidor de actualizaciones prohíben el análisis.", "The proxy or the update server forbids the scan.", "Excepciones del proxy y registros de IIS del WSUS.", "Proxy exceptions and the IIS logs on the WSUS server.", "mecm-sccm-desplegar-parches"),
 ("0x8007027F", "639 ERROR_INSUFFICIENT_POWER", "No hay energía suficiente para la operación.", "There is not enough power for the operation.", "Cargar la batería por encima del 40 % y reintentar.", "Charge the battery above 40% and retry.", PW),
 ("0xC00002DE", "STATUS_INSUFFICIENT_POWER", "Firmware: batería insuficiente.", "Firmware: insufficient battery.", "Cargar y reiniciar. El cargador solo no basta.", "Charge and restart. The charger alone is not enough.", PW),
 ("0xC00002D3", "STATUS_POWER_STATE_INVALID", "Firmware: el cargador no estaba conectado.", "Firmware: the charger was not connected.", "Conectar el cargador y reiniciar.", "Connect the charger and restart.", PW),
]),
("intune", "Intune e instaladores", "Intune and installers", "Errores de aplicaciones Win32. Al lado, el código del instalador en decimal.", "Win32 app errors. Next to each, the installer's code in decimal.", [
 ("0x87D1041C", "-2016345060", "El instalador acabó bien, pero la regla de detección no encontró la aplicación.", "The installer finished fine, but the detection rule did not find the app.", "Comprobar la ruta, la versión y el código de producto de la regla.", "Check the path, version and product code in the rule.", "intune-error-0x87d1041c"),
 ("0x80070643", "1603", "Error grave del instalador MSI.", "Fatal MSI installer error.", "Buscar «Return value 3» en el registro detallado.", "Look for \"Return value 3\" in the verbose log.", W3),
 ("0x80070642", "1602", "El usuario canceló la instalación.", "The user cancelled the installation.", "Añadir el parámetro silencioso /qn.", "Add the silent switch /qn.", W3),
 ("0x80070652", "1618", "Hay otra instalación en marcha.", "Another installation is in progress.", "Nada: Intune lo reintenta.", "Nothing: Intune retries.", W3),
 ("0x80070653", "1619", "No se puede abrir el paquete.", "The package cannot be opened.", "MSI incompleto o ruta equivocada.", "Incomplete MSI or wrong path.", W3),
 ("0x80070661", "1633", "Arquitectura no compatible.", "Architecture not supported.", "Revisar los requisitos: x64 o ARM64.", "Check the requirements: x64 or ARM64.", W3),
 ("0x80070666", "1638", "Ya hay otra versión instalada.", "Another version is already installed.", "Supersedencia, o desinstalar antes.", "Supersedence, or uninstall first.", W3),
 ("0x80070667", "1639", "Un parámetro del comando no es válido.", "A parameter in the command is not valid.", "Comillas y propiedades del comando.", "Quotes and properties in the command.", W3),
 ("0x80070005", "5 ERROR_ACCESS_DENIED", "Acceso denegado.", "Access denied.", "Instalar como sistema, no como usuario.", "Install as system, not as the user.", W3),
 ("0x80070001", "1", "Error genérico, a menudo de un script.", "Generic error, often from a script.", "El registro del propio script.", "The script's own log.", W3),
 ("0x8007EA61", "60001 PSAppDeployToolkit", "Error en el script de PSAppDeployToolkit.", "Error in the PSAppDeployToolkit script.", "El registro de C:\\Windows\\Logs\\Software.", "The log in C:\\Windows\\Logs\\Software.", W3),
 ("0x8007EA62", "60002 PSAppDeployToolkit", "Falló la ejecución del instalador desde el script.", "Running the installer from the script failed.", "Probar el instalador a mano con los mismos parámetros.", "Run the installer by hand with the same parameters.", W3),
 ("0x8007EA68", "60008 PSAppDeployToolkit", "El script no pudo cargar sus propios archivos.", "The script could not load its own files.", "Comprobar que el paquete lleva la carpeta del kit.", "Check that the package includes the toolkit's folder.", W3),
 ("0x8007EA6C", "60012 PSAppDeployToolkit", "El usuario aplazó la instalación o el aviso caducó.", "The user deferred the installation or the prompt timed out.", "Esperar al siguiente intento o quitar el aplazamiento.", "Wait for the next attempt or remove the deferral.", W3),
 ("3010", "1641", "No es un error: falta reiniciar.", "Not an error: a restart is pending.", "Dejarlo como reinicio en los códigos de retorno.", "Keep it as a reboot in the return codes.", W3),
]),
("entra", "Inicio de sesión en Microsoft 365 (Entra ID)", "Microsoft 365 sign-in (Entra ID)", "Códigos AADSTS del registro de inicios de sesión.", "AADSTS codes in the sign-in logs.", [
 ("50126", "AADSTS50126", "Usuario o contraseña incorrectos.", "Wrong username or password.", "Quitar la contraseña antigua guardada en el equipo.", "Remove the old password saved on the device.", OUT),
 ("50053", "AADSTS50053", "Cuenta bloqueada por demasiados intentos.", "Account locked after too many attempts.", "Buscar el dispositivo que sigue probando, a menudo un móvil.", "Find the device that keeps trying, often a phone.", OUT),
 ("50076", "AADSTS50076 50079", "Hace falta MFA o registrarla.", "MFA is required or has to be registered.", "Completar el registro en aka.ms/mysecurityinfo.", "Complete the registration at aka.ms/mysecurityinfo.", OUT),
 ("50173", "AADSTS50173", "La sesión caducó tras cambiar la contraseña.", "The session expired after a password change.", "Cerrar sesión en Office y volver a entrar.", "Sign out of Office and back in.", OUT),
 ("53003", "AADSTS53003", "Bloqueado por acceso condicional.", "Blocked by Conditional Access.", "Mirar la pestaña de acceso condicional del intento.", "Look at the Conditional Access tab of the attempt.", OUT),
]),
("sistema", "Visor de eventos: sistema y servicios", "Event Viewer: system and services", "Registro Sistema, salvo que se diga otra cosa.", "System log, unless stated otherwise.", [
 ("41", "Kernel-Power", "El equipo se reinició sin apagarse bien.", "The device restarted without shutting down cleanly.", "Corte de luz, batería, cuelgue o botón de apagado.", "Power cut, battery, hang or power button.", SRV),
 ("6008", "EventLog", "El apagado anterior fue inesperado.", "The previous shutdown was unexpected.", "Sin un 1074 antes, fue un corte o un cuelgue.", "With no 1074 before it, it was a power cut or a hang.", SRV),
 ("1074", "User32", "Alguien o algo pidió el reinicio.", "Someone or something requested the restart.", "El evento dice quién, desde qué programa y por qué.", "The event says who, from which program and why.", SRV),
 ("7000", "Service Control Manager", "Un servicio no se ha podido iniciar.", "A service failed to start.", "Leer el motivo: cuenta, archivo o dependencia.", "Read the reason: account, file or dependency.", GM),
 ("7009", "Service Control Manager", "El servicio tardó demasiado en iniciarse.", "The service took too long to start.", "Mirar qué más arrancaba a la vez y reintentar.", "See what else was starting at the same time and retry.", PL),
 ("7031", "Service Control Manager", "Un servicio se cerró de forma inesperada.", "A service terminated unexpectedly.", "Ver cuántas veces se repite y su registro propio.", "See how often it repeats, and its own log.", SRV),
 ("7038", "Service Control Manager", "El servicio no pudo iniciar sesión con su cuenta.", "The service could not log on with its account.", "Contraseña caducada: actualizarla o pasar a una gMSA.", "Expired password: update it or move to a gMSA.", GM),
 ("1511", "User Profile Service", "Windows no encuentra el perfil local y entra con uno temporal.", "Windows cannot find the local profile and signs in with a temporary one.", "La clave del usuario en ProfileList.", "The user's key in ProfileList.", "windows-11-perfil-temporal"),
 ("1515", "User Profile Service", "Windows ha guardado una copia del perfil (la clave .bak).", "Windows has backed up the profile (the .bak key).", "Buscar la clave .bak en ProfileList.", "Look for the .bak key in ProfileList.", "windows-11-perfil-temporal"),
 ("1500", "User Profile Service", "El perfil del usuario no se ha podido cargar.", "The user's profile could not be loaded.", "NTUSER.DAT y el espacio libre en C:.", "NTUSER.DAT and the free space on C:.", "windows-11-perfil-temporal"),
 ("7041", "Service Control Manager", "La cuenta no tiene permiso para iniciar sesión como servicio.", "The account lacks the right to log on as a service.", "Asignar el derecho por GPO.", "Assign the right by GPO.", GM),
 ("1000", "Application Error", "Una aplicación se ha cerrado por un error.", "An application crashed.", "Si se repite, el nombre del módulo dice por dónde seguir.", "If it repeats, the module name says where to go next.", "windows-diagnostico-basico"),
 ("153", "disk 7 51", "El disco da errores o repite operaciones.", "The disk reports errors or retries operations.", "Hacer copia y revisar el disco con el fabricante.", "Back up and check the disk with the manufacturer.", "windows-diagnostico-basico"),
 ("322", "Task Scheduler", "La tarea no se lanzó porque la anterior sigue en marcha.", "The task did not start because the previous run is still going.", "Ver qué se ha quedado colgado.", "See what has hung.", TS),
 ("0x800710E0", "Task Scheduler", "El operador o el administrador ha rechazado la petición.", "The operator or administrator has refused the request.", "Permiso para iniciar sesión como proceso por lotes.", "The right to log on as a batch job.", TS),
 ("0x8007010B", "Task Scheduler", "El directorio de inicio de la tarea no existe.", "The task's start directory does not exist.", "Corregir «Iniciar en».", "Correct \"Start in\".", TS),
]),
("seguridad", "Visor de eventos: seguridad y auditoría", "Event Viewer: security and auditing", "Registro Seguridad. Solo aparecen si la auditoría está activada.", "Security log. They only appear if auditing is turned on.", [
 ("4624", "", "Inicio de sesión correcto.", "Successful logon.", "Mirar el tipo de inicio y el protocolo (NTLM o Kerberos).", "Look at the logon type and the protocol (NTLM or Kerberos).", "gpo-de-seguridad-base"),
 ("4625", "0xC0000234", "Inicio de sesión fallido.", "Failed logon.", "El estado dice el motivo: 0xC0000234 es cuenta bloqueada.", "The status gives the reason: 0xC0000234 is a locked account.", AU),
 ("4672", "", "Sesión con privilegios de administrador.", "Session with administrator privileges.", "Comprobar que la cuenta y el equipo son los esperados.", "Check that the account and the device are the expected ones.", AU),
 ("4688", "", "Se ha creado un proceso.", "A process was created.", "Activar la línea de comandos en el evento.", "Turn on the command line in the event.", AU),
 ("4719", "", "Ha cambiado la directiva de auditoría.", "The audit policy was changed.", "Ver quién lo hizo: puede ser alguien borrando huellas.", "See who did it: it may be someone covering their tracks.", AU),
 ("4720", "", "Se ha creado una cuenta de usuario.", "A user account was created.", "Comprobar que hay una petición detrás.", "Check that there is a request behind it.", DEL),
 ("4726", "", "Se ha borrado una cuenta de usuario.", "A user account was deleted.", "Ver quién y recuperarla de la papelera de AD.", "See who and restore it from the AD Recycle Bin.", DEL),
 ("4728", "4732 4756", "Se ha añadido un miembro a un grupo de seguridad.", "A member was added to a security group.", "Vigilar los grupos con privilegios.", "Watch the privileged groups.", AU),
 ("4738", "", "Se ha cambiado una cuenta de usuario.", "A user account was changed.", "Dice qué atributos, no el valor anterior.", "It says which attributes, not the old value.", DEL),
 ("4740", "", "Se ha bloqueado una cuenta.", "An account was locked out.", "Está en el DC con el rol PDC y dice el equipo de origen.", "It is on the DC with the PDC role and names the source device.", AU),
 ("4767", "", "Se ha desbloqueado una cuenta.", "An account was unlocked.", "Ver quién la desbloqueó y si se repite.", "See who unlocked it and whether it repeats.", DEL),
 ("4771", "4768", "Ha fallado la autenticación previa de Kerberos.", "Kerberos pre-authentication failed.", "Trae la IP del equipo que lo intentó.", "It carries the IP of the device that tried.", AU),
 ("4776", "NTLM", "El controlador ha validado unas credenciales NTLM.", "The domain controller validated NTLM credentials.", "Sirve para saber quién sigue usando NTLM.", "Useful to find who still uses NTLM.", AU),
 ("5136", "", "Se ha modificado un objeto del directorio.", "A directory object was modified.", "Trae el valor anterior y el nuevo.", "It carries the old and the new value.", DEL),
 ("4104", "PowerShell 4103", "Se ha registrado el contenido de un script de PowerShell.", "The content of a PowerShell script was logged.", "Está en el registro operativo de PowerShell.", "It is in the PowerShell operational log.", "gpo-de-seguridad-base"),
]),
("active-directory", "Active Directory y SYSVOL", "Active Directory and SYSVOL", "Errores de repadmin y dcdiag, y eventos de los controladores de dominio.", "repadmin and dcdiag errors, and domain controller events.", [
 ("1722", "RPC", "El servidor RPC no está disponible.", "The RPC server is unavailable.", "Firewall entre sedes: TCP 135 y puertos dinámicos.", "Firewall between sites: TCP 135 and dynamic ports.", AD),
 ("8524", "DNS", "Falló la búsqueda de DNS del otro controlador.", "The DNS lookup of the other controller failed.", "Revisar los registros DNS del controlador de origen.", "Check the source controller's DNS records.", AD),
 ("8453", "", "Acceso de replicación denegado.", "Replication access was denied.", "Permisos de replicación en la partición.", "Replication permissions on the partition.", AD),
 ("8456", "8457", "El servidor rechaza peticiones de replicación.", "The server is rejecting replication requests.", "Suele haberse puesto en cuarentena: buscar el evento 2095.", "It has usually quarantined itself: look for event 2095.", AD),
 ("8606", "1988", "Hay objetos persistentes en un controlador.", "There are lingering objects on a controller.", "repadmin /removelingeringobjects, primero en modo aviso.", "repadmin /removelingeringobjects, in advisory mode first.", AD),
 ("2095", "2103 USN rollback", "Se restauró un controlador de forma no compatible.", "A controller was restored in an unsupported way.", "No forzar la replicación: degradarlo y volver a promoverlo.", "Do not force replication: demote it and promote it again.", AD),
 ("2213", "DFSR", "SYSVOL dejó de replicar tras un apagado brusco.", "SYSVOL stopped replicating after a dirty shutdown.", "Hacer copia y reanudar con el comando del evento.", "Back up and resume with the command in the event.", AD),
 ("4012", "DFSR", "SYSVOL lleva demasiado tiempo sin replicar.", "SYSVOL has gone too long without replicating.", "Sincronización no autoritativa de ese controlador.", "Non-authoritative sync of that controller.", AD),
 ("4614", "4604 DFSR", "SYSVOL espera la primera sincronización.", "SYSVOL is waiting for its initial sync.", "Cuando termina, aparece el 4604.", "When it finishes, 4604 appears.", AD),
 ("5719", "NETLOGON", "El equipo no encontró un controlador de dominio al arrancar.", "The device found no domain controller at boot.", "Red o DNS en el arranque.", "Network or DNS at boot.", SRV),
 ("3210", "NETLOGON", "El equipo no puede autenticarse en el dominio.", "The device cannot authenticate with the domain.", "Reparar la relación de confianza sin sacarlo del dominio.", "Repair the trust without leaving the domain.", TR),
 ("5722", "NETLOGON", "El controlador rechaza la sesión de un equipo.", "The controller rejects a device's session.", "Es la otra cara del 3210: el evento da el nombre.", "It is the other side of 3210: the event gives the name.", TR),
]),
("gpo", "Directivas de grupo (GPO)", "Group Policy (GPO)", "Registro operativo de GroupPolicy y registro Sistema.", "GroupPolicy operational log and System log.", [
 ("5312", "", "Lista de GPO que se aplican.", "List of the GPOs that apply.", "Si la tuya no está, mirar el 5313.", "If yours is not there, look at 5313.", "gpresult-informe-html"),
 ("5313", "", "Lista de GPO descartadas, con el motivo.", "List of discarded GPOs, with the reason.", "Compararlo con el informe de gpresult.", "Compare it with the gpresult report.", "gpresult-informe-html"),
 ("8001", "8000", "Cuánto tardó en aplicarse la directiva.", "How long the policy took to apply.", "Si son minutos, buscar los 5016 del mismo momento.", "If it is minutes, look for the 5016 events of that moment.", "windows-11-inicio-de-sesion-lento"),
 ("5016", "", "Tiempo de cada extensión: unidades, impresoras, registro…", "Time of each extension: drives, printers, registry…", "La que más milisegundos tiene es la que frena.", "The one with the most milliseconds is the slow one.", "windows-11-inicio-de-sesion-lento"),
 ("4098", "Group Policy Drive Maps Printers", "No se pudo aplicar una preferencia, como una unidad o una impresora.", "A preference, such as a drive or a printer, could not be applied.", "El código que trae dice si es permiso, ruta o nombre.", "The code it carries says whether it is permission, path or name.", "gpo-unidades-de-red"),
 ("1112", "Software Installation", "La instalación de software espera al siguiente arranque.", "Software installation is waiting for the next boot.", "Activar «Esperar siempre a la red» y reiniciar.", "Turn on \"Always wait for the network\" and restart.", "gpo-plantillas-admx"),
]),
("iis", "IIS", "IIS", "Origen WAS, en el registro Sistema.", "WAS source, in the System log.", [
 ("5002", "WAS 503", "El grupo de aplicaciones se ha desactivado tras varios fallos.", "The application pool was disabled after several failures.", "Buscar por qué se cae antes de volver a iniciarlo.", "Find out why it crashes before starting it again.", "iis-sitios-enlaces"),
 ("5021", "WAS 503", "La identidad del grupo de aplicaciones no es válida.", "The application pool's identity is invalid.", "Contraseña caducada de la cuenta del grupo.", "Expired password of the pool's account.", "iis-sitios-enlaces"),
 ("5074", "WAS", "El grupo se ha reciclado por tiempo.", "The pool was recycled on schedule.", "Mover el reciclado fuera del horario de trabajo.", "Move recycling out of working hours.", "iis-logs-w3c"),
 ("5186", "WAS", "El proceso se cerró por inactividad.", "The process was shut down for inactivity.", "Por eso la primera petición de la mañana es lenta.", "That is why the first request in the morning is slow.", "iis-logs-w3c"),
]),
("defender", "Microsoft Defender", "Microsoft Defender", "Registro operativo de Windows Defender.", "Windows Defender operational log.", [
 ("1116", "1117", "Defender ha detectado una amenaza (1116) y ha actuado (1117).", "Defender detected a threat (1116) and took action (1117).", "Comprobar la ruta: puede ser un programa propio.", "Check the path: it may be one of your own programs.", "it-ot-integrar"),
 ("1123", "1124", "El acceso controlado a carpetas ha bloqueado un programa.", "Controlled folder access blocked a program.", "El 1124 es lo mismo en modo auditoría.", "1124 is the same in audit mode.", ASR),
 ("1126", "1125", "La protección de red ha bloqueado una conexión.", "Network protection blocked a connection.", "El 1125 es lo mismo en modo auditoría.", "1125 is the same in audit mode.", ASR),
]),
("sql", "SQL Server", "SQL Server", "Errores del motor.", "Database engine errors.", [
 ("9002", "", "El registro de transacciones está lleno.", "The transaction log is full.", "Mirar log_reuse_wait_desc antes de tocar nada.", "Look at log_reuse_wait_desc before touching anything.", "sql-server-mantenimiento"),
 ("823", "824 825", "Errores de lectura o escritura que anuncian corrupción.", "Read or write errors that announce corruption.", "DBCC CHECKDB y revisar el almacenamiento.", "DBCC CHECKDB and check the storage.", "sql-server-mantenimiento"),
]),
("otros", "Red, impresoras y acceso remoto", "Network, printers and remote access", "Códigos que no encajan en los grupos anteriores.", "Codes that do not fit the groups above.", [
 ("0x80090322", "WinRM Kerberos SPN", "PowerShell remoto: Kerberos falla por el SPN del servidor.", "PowerShell remoting: Kerberos fails because of the server's SPN.", "Buscar con setspn -Q quién tiene registrado HTTP/servidor.", "Use setspn -Q to find who has HTTP/server registered.", "powershell-remoto-winrm"),
 ("0x0000011B", "", "Windows no puede conectarse a la impresora de red.", "Windows cannot connect to the network printer.", "Controlador firmado y en el servidor de impresión.", "A signed driver, on the print server.", "impresoras-instalar"),
 ("0x00000020", "FSLogix", "El disco de perfil de FSLogix está en uso.", "The FSLogix profile disk is in use.", "Cerrar la sesión que quedó colgada en otro host.", "Close the session left hanging on another host.", "azure-virtual-desktop"),
 ("0xC0000071", "FreeRADIUS", "Wi-Fi corporativa: la contraseña del usuario ha caducado.", "Corporate Wi-Fi: the user's password has expired.", "Cambiar la contraseña y volver a conectar.", "Change the password and connect again.", "freeradius-wifi"),
 ("6273", "NPS RADIUS", "El servidor de directivas de red ha denegado el acceso.", "The network policy server denied access.", "El código de motivo dice qué directiva o qué certificado falla.", "The reason code says which policy or certificate fails.", "cisco-gestion-segura"),
 ("1020", "DHCP", "El ámbito de DHCP está casi lleno.", "The DHCP scope is nearly full.", "Acortar la concesión o ampliar el rango.", "Shorten the lease or extend the range.", "dns-y-dhcp"),
]),
]
