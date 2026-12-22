# Site Guard

Site Guard helps organisations find website problems before their customers do.

## The problem

When a website goes down, a business can lose sales and trust. Too often, it
hears about the problem from a customer first. The impact depends on the
organisation:

- **Banks:** customers may be unable to reach their accounts or get help
- **Healthcare providers:** patients may be unable to book or find information
- **Manufacturers and energy companies:** customers and suppliers may be unable
  to order, find product information or get support

The cause is not always the website itself. A failed update, an expired
certificate, a network fault or a power problem can all take a service offline.
Manual checks are easy to miss, so Site Guard will automate them.

## What it will do

- Check whether a website is up and how quickly it responds
- Warn the owner before a security certificate expires
- Check for weak email and website security settings
- Send an alert when something fails, and again when it recovers

## How I am building it

I am building this as a learning project, using practices that larger
organisations expect:

- Changes are tested before release
- Access is limited to what each person or system needs
- Passwords and keys are never stored in the code
- Backups are tested by restoring them

## Status

Started in December 2026. First goal: a checker running on a Linux server.

- [ ] Website checker on Linux
- [ ] AWS infrastructure built with Terraform
- [ ] Docker containers and an automated pipeline
- [ ] Security scans, monitoring and alerts
- [ ] Tested recovery and a live pilot

## Later ideas

- Monitor backup power (UPS) health, so a weak battery is found before a power
  cut causes an outage

## Responsible use

Only monitor websites you own or have written permission to check.