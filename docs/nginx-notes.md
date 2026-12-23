# Breaking and fixing Nginx

Date: 23 December 2026

## Setup
Ubuntu server running Nginx. The firewall (ufw) allows only SSH and HTTP.

## Incident 1: website down
- **Symptom:** curl could not connect to localhost on port 80
- **Evidence:** `systemctl is-active nginx` said `inactive`
- **Cause:** the Nginx service was stopped (on purpose, for practice)
- **Fix:** `sudo systemctl start nginx`
- **Check:** `curl -I http://localhost` returned `200 OK`

## Incident 2: Nginx would not start
- **Symptom:** restarting Nginx failed with an error
- **Evidence:** `sudo nginx -t` reported "invalid number of arguments in root directive" at line 44
- **Cause:** a missing `;` after `root /var/www/html` (removed on purpose, for practice)
- **Fix:** put the `;` back and started Nginx again
- **Check:** `curl -I http://localhost` returned `200 OK`

## What I check when a website is down
```bash
systemctl is-active nginx         # is it running?
sudo ss -tlnp | grep ':80'        # is it listening on port 80?
curl -I http://localhost          # does it respond?
sudo nginx -t                     # are the settings valid?
sudo ufw status                   # is the firewall allowing it?
```

## What I learned
One missing semicolon can stop a whole website, so I test the settings with `sudo nginx -t` before I restart Nginx.
