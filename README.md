# RBAC-and-Authentication-Mini-App
This assignment is a simple Python script that shows the basic ideas of authentication, user roles, and access control.

Authentication means identifying who a user is. The login is simulated using hardcoded usernames instead of a real login system.

The script has two roles: admin and user. Each role is given different access. The admin can use the admin action, and the user can use the user action. If someone tries to access an action that does not match their role, the program prints “Access denied.”

CIA stands for Confidentiality, Integrity, and Availability.

Confidentiality means information should only be accessed by authorized users.
Integrity means information should stay accurate and not be changed by unauthorized people.
Availability means systems and data should be accessible when needed.

My code connects to the CIA triad by showing confidentiality. Confidentiality means making sure information or actions are only available to authorized users. In the script, access is restricted based on role, so only the correct user can access certain parts of the program.
