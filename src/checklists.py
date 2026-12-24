"""Printable checklists (guias/<key>.html). Each group points to the section of the guide that explains it.

CHECKLISTS: key, name es, name en, title es, title en, description es, description en, lede es, lede en, label es, label en,
            start of the guide's slug, number of the tool, fields to fill in [(es, en)],
            groups [(heading es, en, number of the guide's section that explains it, [(what es, what en, command, right if es, right if en)])].
build.py fails if the guide or the section does not exist."""

CHECKLISTS = [
("checklist-salud-active-directory", "Salud de Active Directory", "Active Directory health",
 "Checklist de salud de Active Directory", "Active Directory health checklist",
 "Checklist imprimible de Active Directory: dcdiag, replicación, DNS, SYSVOL, hora y roles FSMO, con el comando y el resultado correcto. Sin registro.",
 "Printable Active Directory checklist: dcdiag, replication, DNS, SYSVOL, time and FSMO roles, with the command and the right result. No sign-up.",
 "Dieciséis comprobaciones con su comando y lo que tiene que salir. Para la revisión semanal, o antes y después de tocar un controlador de dominio.",
 "Sixteen checks with the command and what you should see. For the weekly review, or before and after you touch a domain controller.",
 "Lista para imprimir", "Printable checklist",
 "active-directory-comprobar-la-salud", "19",
 [("Dominio", "Domain"), ("Fecha", "Date"), ("Hecho por", "Done by")],
 [("Estado general", "General state", 1, [
    ("Todos los controladores responden, y no hay ninguno que no conozcas", "Every domain controller answers, and there is none you do not know",
     "Get-ADDomainController -Filter * | Select-Object Name, Site, IPv4Address", "La lista coincide con tu documentación", "The list matches your documentation"),
    ("Las pruebas generales pasan en todos", "The general tests pass on all of them", "dcdiag /e /q", "No devuelve nada", "It returns nothing")]),
  ("Replicación", "Replication", 2, [
    ("El resumen no tiene errores", "The summary shows no errors", "repadmin /replsummary", "0 errores y un delta de minutos u horas, no de días", "0 fails and a delta of minutes or hours, not days"),
    ("Ningún vínculo falla", "No link is failing", "repadmin /showrepl * /csv", "Number of Failures = 0 en todas las filas", "Number of Failures = 0 on every row"),
    ("No hay cola en ningún controlador", "No domain controller has a queue", "repadmin /queue DC01", "Cero o pocas peticiones, y bajando", "Zero or few requests, and going down")]),
  ("DNS", "DNS", 3, [
    ("El DNS pasa en todos los controladores", "DNS passes on every domain controller", "dcdiag /test:dns /e /v", "PASS en la tabla resumen", "PASS in the summary table"),
    ("Ningún controlador usa un DNS externo en su tarjeta de red", "No domain controller uses an external DNS server on its network card", "ipconfig /all", "Solo otros controladores y él mismo", "Only other domain controllers and itself"),
    ("Los registros de cada controlador existen", "Each domain controller's records exist", "dcdiag /test:dns /s:DC01 /DnsRecordRegistration", "PASS en la columna RReg", "PASS in the RReg column")]),
  ("SYSVOL y directivas", "SYSVOL and policies", 4, [
    ("SYSVOL replica con DFSR, no con FRS", "SYSVOL replicates with DFSR, not FRS", "dfsrmig /getmigrationstate", "Eliminado en todos los controladores", "Eliminated on every domain controller"),
    ("SYSVOL y NETLOGON están compartidos en cada uno", "SYSVOL and NETLOGON are shared on each one", "net share", "Aparecen los dos", "Both are listed"),
    ("DFSR está en estado normal", "DFSR is in its normal state", "Get-DfsrState -ComputerName DC01", "Vacío, o ficheros que desaparecen en minutos", "Empty, or files that clear within minutes")]),
  ("Hora y roles", "Time and roles", 5, [
    ("Todos tienen la misma hora que el emulador de PDC", "All of them agree with the PDC emulator on the time", "w32tm /monitor", "Desfase de pocos segundos como mucho", "An offset of a few seconds at most"),
    ("Los cinco roles FSMO están en servidores que existen", "The five FSMO roles are on servers that exist", "netdom query fsmo", "Cinco nombres de controladores vivos", "Five names of live domain controllers")]),
  ("Que no dependa de tu memoria", "So that it does not depend on your memory", 6, [
    ("La revisión diaria se ejecuta sola y alguien lee el resultado", "The daily check runs by itself and someone reads the result", "", "El fichero de hoy existe", "Today's file exists"),
    ("Hay una copia del estado del sistema reciente y probada", "There is a recent, tested system state backup", "repadmin /showbackup", "Una fecha reciente en cada partición", "A recent date on each partition"),
    ("Lo que ha fallado tiene un ticket", "Whatever failed has a ticket", "", "Número de ticket anotado abajo", "Ticket number written below")])]),

("checklist-migracion-windows-11", "Migración a Windows 11", "Windows 11 migration",
 "Checklist de migración a Windows 11", "Windows 11 migration checklist",
 "Checklist imprimible para migrar a Windows 11: requisitos, aplicaciones, piloto, olas, el día siguiente y la vuelta atrás. Sin registro.",
 "Printable checklist for a Windows 11 migration: requirements, applications, pilot, waves, the day after and the way back. No sign-up.",
 "Veinte puntos, del inventario a retirar el último Windows 10. Imprime una por sede o por ola.",
 "Twenty points, from the inventory to retiring the last Windows 10. Print one per site or per wave.",
 "Lista para imprimir", "Printable checklist",
 "windows-11-migrar", "80",
 [("Sede u ola", "Site or wave"), ("Fecha", "Date"), ("Responsable", "Owner")],
 [("Hardware", "Hardware", 1, [
    ("Inventario con modelo, procesador, TPM y usuario de cada equipo", "Inventory with the model, processor, TPM and user of each device", "", "No queda ningún equipo sin dueño", "No device is left without an owner"),
    ("TPM 2.0 presente y listo", "TPM 2.0 present and ready", "Get-Tpm | Select-Object TpmPresent, TpmReady", "True y True", "True and True"),
    ("Arranque seguro activo", "Secure Boot turned on", "Confirm-SecureBootUEFI", "True", "True"),
    ("Procesador en la lista de Microsoft, 4 GB de RAM y 64 GB de disco", "Processor on Microsoft's list, 4 GB of RAM and 64 GB of disk", "", "El informe de preparación de Intune lo marca como apto", "The Intune readiness report marks it as capable"),
    ("Los equipos que no cumplen tienen fecha de sustitución", "Devices that do not qualify have a replacement date", "", "Ninguno se fuerza", "None is forced")]),
  ("Aplicaciones", "Applications", 2, [
    ("Lista de aplicaciones por equipo de trabajo, con quien da el visto bueno", "List of applications per team, with the person who approves each one", "", "Un nombre por aplicación", "One name per application"),
    ("Declaración de soporte del proveedor para la versión exacta de Windows 11", "The vendor's support statement for the exact Windows 11 version", "", "Guardada junto a la lista", "Filed with the list"),
    ("Complementos de Excel, impresión y .NET Framework 3.5 probados", "Excel add-ins, printing and .NET Framework 3.5 tested", "", "Probados por un usuario, no por IT", "Tested by a user, not by IT")]),
  ("Piloto", "Pilot", 3, [
    ("Dos o tres equipos por grupo de usuarios, con el mismo método que usarás después", "Two or three devices per user group, with the same method you will use later", "", "Nada hecho a mano", "Nothing done by hand"),
    ("Una o dos semanas de trabajo real", "One or two weeks of real work", "", "Con un cierre de mes, si puede ser", "Including a month end, if possible"),
    ("Fallos cerrados o aceptados por escrito", "Faults closed or accepted in writing", "", "Ninguno abierto sin decisión", "None open without a decision")]),
  ("Cada ola", "Each wave", 5, [
    ("Usuarios avisados con fecha, duración y a quién llamar", "Users told the date, how long it takes and who to call", "", "Una semana antes y el día anterior", "A week before and the day before"),
    ("Copia de los datos que no están en OneDrive ni en red", "A copy of the data that is not in OneDrive or on the network", "", "Comprobada, no supuesta", "Checked, not assumed"),
    ("Drivers aprobados en el paquete, sobre todo la gráfica", "Approved drivers in the package, above all the graphics one", "", "Mismo modelo ya probado en el piloto", "Same model already tested in the pilot"),
    ("Foto de los puestos con varios monitores", "A photo of the desks with several monitors", "", "Pantallas, cables y base", "Screens, cables and dock")]),
  ("El día siguiente", "The day after", 6, [
    ("Alguien recorre los equipos antes de que lleguen los usuarios", "Someone walks the desks before the users arrive", "", "Inicio de sesión, pantallas, impresora y aplicaciones", "Sign-in, screens, printer and applications"),
    ("Ningún equipo usa el adaptador gráfico genérico", "No device is using the generic display adapter", "Get-PnpDevice -Class Display", "Sale la tarjeta, no Microsoft Basic Display Adapter", "It shows the card, not Microsoft Basic Display Adapter"),
    ("La vuelta atrás sigue disponible y sabes hasta cuándo", "The way back is still available and you know until when", "DISM /Online /Get-OSUninstallWindow", "10 días si no lo has ampliado", "10 days unless you extended it")]),
  ("Cierre", "Closing", 7, [
    ("Equipos actualizados, pendientes y con error, revisados cada mañana", "Devices updated, pending and failed, reviewed every morning", "", "Los errores con su código y su ticket", "Errors with their code and ticket"),
    ("Los Windows 10 que quedan tienen ESU o fecha de retirada", "The remaining Windows 10 devices have ESU or a retirement date", "", "Ninguno sin parches de seguridad", "None without security patches")])]),
]
