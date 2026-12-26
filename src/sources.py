"""Official documentation shown at the end of a guide: {start of the slug: [(site, url, what it covers es, en)]}.

Only pages of the maker of the product. Microsoft Learn links carry no language, so the reader gets the page in their own.
build.py fails if a start matches no guide or more than one."""

MS = "https://learn.microsoft.com/"
ML = "Microsoft Learn"
ZX = "https://www.zabbix.com/documentation/7.0/en/manual/"
GMSA = MS + "windows-server/identity/ad-ds/manage/group-managed-service-accounts/group-managed-service-accounts/"
ARUBA = "https://arubanetworking.hpe.com/techdocs/AOS-Switch/16.11/"

SOURCES = {
"pms-hotelero": [
 ("Oracle", "https://docs.oracle.com/en/industries/hospitality/opera-cloud/25.4/ocsuh/t_checking_in_multiple_reservations_mass_check_in.htm", "OPERA Cloud: check-in de varias reservas y estado de las habitaciones", "OPERA Cloud: checking in several reservations and room status"),
 ("Oracle", "https://docs.oracle.com/en/industries/hospitality/integration-platform/ohipu/c_property_interfaces.htm", "Interfaces del PMS: IFC8, FIAS y XML_POS", "PMS property interfaces: IFC8, FIAS and XML_POS"),
 ("Ministerio del Interior", "https://www.interior.gob.es/opencms/es/servicios-al-ciudadano/hospedajes-y-alquiler-de-vehiculos/", "Registro de viajeros y SES.HOSPEDAJES", "Guest registration and SES.HOSPEDAJES (in Spanish)"),
],
"active-directory-comprobar-la-salud": [
 (ML, MS + "windows-server/administration/windows-commands/dcdiag", "dcdiag: todas las pruebas y sus parámetros", "dcdiag: every test and its parameters"),
 (ML, MS + "troubleshoot/windows-server/active-directory/diagnose-replication-failures", "Diagnosticar fallos de replicación de Active Directory", "Diagnose Active Directory replication failures"),
 (ML, MS + "troubleshoot/windows-server/group-policy/force-authoritative-non-authoritative-synchronization", "Sincronización autoritativa y no autoritativa de SYSVOL con DFSR", "Authoritative and non-authoritative SYSVOL sync with DFSR"),
],
"powershell-remoto": [
 (ML, MS + "windows/win32/winrm/installation-and-configuration-for-windows-remote-management", "Instalar y configurar WinRM", "Install and configure WinRM"),
 (ML, MS + "powershell/scripting/security/remoting/winrm-security", "Seguridad de PowerShell remoto con WinRM", "Security of PowerShell remoting over WinRM"),
 (ML, MS + "powershell/scripting/security/remoting/ps-remoting-second-hop", "El segundo salto: opciones, ventajas e inconvenientes", "The second hop: options, pros and cons"),
 (ML, MS + "powershell/scripting/security/remoting/jea/overview", "Just Enough Administration (JEA)", "Just Enough Administration (JEA)"),
],
"windows-server-cuentas-de-servicio": [
 (ML, GMSA + "group-managed-service-accounts-overview", "Qué son las gMSA y qué requisitos tienen", "What gMSAs are and what they require"),
 (ML, GMSA + "create-the-key-distribution-services-kds-root-key", "Crear la clave raíz de KDS", "Create the KDS root key"),
 (ML, GMSA + "manage-group-managed-service-accounts", "Crear, instalar y administrar una gMSA", "Create, install and manage a gMSA"),
],
"gpo-plantillas-admx": [
 (ML, MS + "troubleshoot/windows-client/group-policy/create-and-manage-central-store", "Crear y administrar el almacén central de plantillas", "Create and manage the Central Store"),
 (ML, MS + "deployedge/configure-microsoft-edge", "Configurar las directivas de Microsoft Edge en Windows", "Configure Microsoft Edge policies on Windows"),
],
"teams-rooms-poner": [
 (ML, MS + "microsoftteams/rooms/create-resource-account", "Crear y configurar la cuenta de recurso de una sala", "Create and configure a room's resource account"),
 (ML, MS + "microsoftteams/rooms/rooms-deploy", "Guía de despliegue de Teams Rooms", "Teams Rooms deployment overview"),
 (ML, MS + "microsoftteams/rooms/managed-meeting-rooms-portal", "Portal de administración de Teams Rooms Pro", "Teams Rooms Pro Management portal"),
],
"zabbix-servidor": [
 ("Zabbix 7.0", ZX + "installation/install_from_packages", "Instalar Zabbix desde los paquetes", "Install Zabbix from packages"),
 ("Zabbix 7.0", ZX + "concepts/agent2", "Zabbix agent 2", "Zabbix agent 2"),
 ("Zabbix 7.0", ZX + "config/triggers/dependencies", "Dependencias entre iniciadores", "Trigger dependencies"),
 ("Zabbix 7.0", ZX + "maintenance", "Periodos de mantenimiento", "Maintenance periods"),
],
"zabbix-windows": [
 ("Zabbix 7.0", ZX + "config/items/itemtypes/zabbix_agent/win_keys", "Claves del agente de Windows, con servicios y registro de eventos", "Windows agent keys, including services and the event log"),
 ("Zabbix 7.0", ZX + "config/items/itemtypes/zabbix_agent/log_items", "Vigilar archivos de registro", "Log file monitoring"),
 ("Zabbix 7.0", ZX + "config/items/userparameters", "Scripts propios con UserParameter", "Your own scripts with UserParameter"),
 ("Zabbix 7.0", ZX + "encryption/using_pre_shared_keys", "Cifrado con clave compartida (PSK)", "Encryption with a pre-shared key (PSK)"),
],
"mecm-sccm-empaquetar": [
 (ML, MS + "intune/configmgr/apps/deploy-use/create-applications", "Crear aplicaciones y tipos de implementación", "Create applications and deployment types"),
 (ML, MS + "intune/configmgr/apps/deploy-use/management-tasks-applications", "Tareas de administración de aplicaciones", "Management tasks for applications"),
 (ML, MS + "intune/configmgr/core/plan-design/hierarchy/log-files", "Referencia de los archivos de registro", "Log file reference"),
],
"mecm-sccm-desplegar-parches": [
 (ML, MS + "intune/configmgr/sum/deploy-use/automatically-deploy-software-updates", "Crear una regla de implementación automática", "Create an automatic deployment rule"),
 (ML, MS + "intune/configmgr/core/clients/manage/collections/use-maintenance-windows", "Cómo funcionan las ventanas de mantenimiento", "How maintenance windows work"),
 (ML, MS + "intune/configmgr/sum/get-started/manage-settings-for-software-updates", "Tiempo máximo de ejecución de una actualización", "Maximum run time of a software update"),
 (ML, MS + "troubleshoot/mem/configmgr/update-management/troubleshoot-software-update-management", "Resolver problemas de actualizaciones, paso a paso", "Troubleshoot software updates, step by step"),
],
"keycloak-sso": [
 ("Keycloak", "https://www.keycloak.org/server/configuration-production", "Configurar Keycloak para producción", "Configuring Keycloak for production"),
 ("Keycloak", "https://www.keycloak.org/server/reverseproxy", "Ponerlo detrás de un proxy inverso", "Configuring a reverse proxy"),
 ("Keycloak", "https://www.keycloak.org/docs/latest/server_admin/index.html", "Guía de administración: LDAP, clientes, roles y OTP", "Server Administration Guide: LDAP, clients, roles and OTP"),
],
"powershell-informe-semanal": [
 (ML, MS + "windows/win32/adschema/a-lastlogontimestamp", "El atributo Last-Logon-Timestamp", "The Last-Logon-Timestamp attribute"),
 (ML, MS + "windows/win32/adschema/a-msds-logontimesyncinterval", "Cada cuántos días se replica ese dato", "How many days apart that value replicates"),
 (ML, MS + "powershell/module/activedirectory/search-adaccount", "Search-ADAccount", "Search-ADAccount"),
 (ML, GMSA + "manage-group-managed-service-accounts", "Administrar cuentas gMSA", "Manage gMSA accounts"),
],
"jamf-pro-enrolar": [
 ("Jamf", "https://learn.jamf.com/r/en-US/jamf-pro-documentation-current/Device_Enrollment_for_Computers", "Inscribir ordenadores Mac", "Device enrollment for computers"),
 ("Jamf", "https://learn.jamf.com/r/en-US/jamf-pro-documentation-current/Smart_Groups", "Grupos inteligentes", "Smart groups"),
 ("Jamf", "https://learn.jamf.com/en-US/bundle/jamf-pro-documentation-current/page/Policy_Management.html", "Crear políticas y ver su estado y sus registros", "Create policies and see their status and logs"),
],
"gpo-unidades-de-red": [
 (ML, MS + "windows-server/identity/ad-ds/manage/group-policy/group-policy-preferences", "Preferencias de directiva de grupo y destinatarios a nivel de elemento", "Group Policy preferences and item-level targeting"),
 (ML, MS + "windows-server/identity/ad-ds/manage/group-policy/group-policy-processing", "Cómo se procesan las directivas de grupo", "How Group Policy is processed"),
 (ML, MS + "windows-server/administration/windows-commands/gpresult", "gpresult y sus parámetros", "gpresult and its parameters"),
],
"veeam-crear": [
 ("Veeam", "https://helpcenter.veeam.com/docs/backup/qsg_vsphere/backup_job.html", "Crear un trabajo de copia", "Creating a backup job"),
 ("Veeam", "https://helpcenter.veeam.com/docs/vbr/qsg/flr.html", "Restaurar archivos de una máquina", "Restoring guest OS files"),
 ("Veeam", "https://helpcenter.veeam.com/docs/vbr/userguide/create_surebackup_job.html", "Comprobar las copias con SureBackup", "Verifying backups with SureBackup"),
],
"esxi-8-instalar": [
 ("Broadcom", "https://techdocs.broadcom.com/us/en/vmware-cis/vsphere/vsphere/8-0/esx-installation-and-setup/installing-and-setting-up-esxi/setting-up-esxi.html", "Configurar ESXi: consola directa y red de gestión", "Setting up ESXi: direct console and management network"),
 ("Broadcom", "https://knowledge.broadcom.com/external/article/435072/esxi-host-was-not-reachable-to-the-defau.html", "Host «Not Responding» por una VLAN de gestión equivocada", "Host \"Not Responding\" because of a wrong management VLAN"),
],
"citrix-inicio-de-sesion": [
 ("Citrix", "https://docs.citrix.com/en-us/citrix-virtual-apps-desktops/director/troubleshoot-deployments/user-issues/user-logon.html", "Diagnosticar inicios de sesión lentos con Director", "Diagnose user logon issues with Director"),
 ("Citrix", "https://docs.citrix.com/us/en/profile-management/2407/troubleshoot/common-issues.html", "Problemas comunes de Profile Management, con los inicios lentos", "Common Profile Management issues, including slow logons"),
],
"active-directory-cuentas-inactivas": [
 (ML, MS + "powershell/module/activedirectory/search-adaccount", "Search-ADAccount: cuentas inactivas, caducadas y bloqueadas", "Search-ADAccount: inactive, expired and locked-out accounts"),
 (ML, MS + "windows/win32/adschema/a-lastlogontimestamp", "El atributo Last-Logon-Timestamp", "The Last-Logon-Timestamp attribute"),
 (ML, MS + "windows-server/identity/ad-ds/get-started/adac/active-directory-recycle-bin", "Activar y usar la papelera de reciclaje de Active Directory", "Enable and use the Active Directory Recycle Bin"),
],
"windows-11-perfil-temporal": [
 (ML, MS + "windows/win32/shell/temporary-user-profiles", "Qué es un perfil temporal", "What a temporary user profile is"),
 (ML, MS + "troubleshoot/windows-server/user-profiles-and-logon/troubleshoot-user-profiles-events", "Resolver problemas de perfiles con los eventos", "Troubleshoot user profiles with events"),
 (ML, MS + "windows/win32/shell/about-user-profiles", "Los perfiles de usuario y NTUSER.DAT", "User profiles and NTUSER.DAT"),
],
"fslogix-contenedores": [
 (ML, MS + "fslogix/how-to-configure-profile-containers", "Configurar contenedores de perfil", "Configure profile containers"),
 (ML, MS + "fslogix/how-to-configure-storage-permissions", "Permisos del recurso compartido", "SMB storage permissions"),
 (ML, MS + "fslogix/troubleshooting-container-locked", "Contenedor bloqueado o en uso", "Container locked or in use"),
 (ML, MS + "fslogix/troubleshooting-old-temp-local-profiles", "Perfiles antiguos, temporales o locales", "Old, temporary or local profiles"),
],
"apache-en-ubuntu": [
 ("Apache", "https://httpd.apache.org/docs/current/vhosts/name-based.html", "Hosts virtuales por nombre", "Name-based virtual hosts"),
 ("Apache", "https://httpd.apache.org/docs/current/mod/mod_log_config.html", "Formatos de registro con mod_log_config", "Log formats with mod_log_config"),
 ("Certbot", "https://eff-certbot.readthedocs.io/en/stable/using.html", "Guía de Certbot: obtener y renovar certificados", "Certbot user guide: getting and renewing certificates"),
],
"switches-hp-aruba-vlan-de-voz": [
 ("HPE Aruba", "https://arubanetworking.hpe.com/techdocs/AOS-CX/10.13/PDF/l2_bridging_6300-6400.pdf", "AOS-CX 10.13, 6300 y 6400: VLAN y VLAN de voz (PDF)", "AOS-CX 10.13, 6300 and 6400: VLANs and voice VLANs (PDF)"),
 ("HPE Aruba", ARUBA + "Aruba%202930F&2930M%20Advanced%20Traffic%20Management%20Guide%20for%20AOS-S%2016.11.pdf", "2930F y 2930M, AOS-S 16.11: VLAN y VLAN de voz (PDF)", "2930F and 2930M, AOS-S 16.11: VLANs and voice VLANs (PDF)"),
 ("HPE Aruba", ARUBA + "Aruba%202930%20M&F%20Management%20and%20Configuration%20Guide%20for%20AOS-S%2016.11.pdf", "2930F y 2930M, AOS-S 16.11: LLDP, LACP y SNMP (PDF)", "2930F and 2930M, AOS-S 16.11: LLDP, LACP and SNMP (PDF)"),
],
"fortigate-revision": [
 ("Fortinet", "https://docs.fortinet.com/document/fortigate/7.4.8/administration-guide/656084/firewall-policy", "FortiOS 7.4: políticas, búsqueda de política y caducidad", "FortiOS 7.4: policies, policy lookup and expiration"),
 ("Fortinet", "https://docs.fortinet.com/document/fortigate/8.0.0/administration-guide/290923/seven-day-rolling-counter-for-policy-hit-counters", "FortiOS 8.0: el contador de usos de los últimos siete días", "FortiOS 8.0: the seven-day hit counter"),
],
}
