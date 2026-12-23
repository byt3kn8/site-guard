# Breaking and fixing Nginx

*23 December 2026 | Ubuntu, Nginx, systemd, ufw*

I broke my own web server on purpose, twice, to practise finding faults from evidence instead of guessing.

## The story
I set up Nginx on an Ubuntu server, with a firewall that allows only SSH and HTTP. Once the site was working, I started breaking it.

First, I stopped the service. The site went down straight away, and one command showed why: Nginx was inactive.

The second fault was harder. I removed a single semicolon from the settings file, and Nginx refused to start. Testing the settings with `sudo nginx -t` pointed me to line 44, but the real mistake was a few lines above it. Nginx had kept reading past the missing semicolon and only got stuck later. I put it back, started Nginx and confirmed the site was working again.

## The incidents

| | 1. Website down | 2. Nginx would not start |
|---|---|---|
| **Symptom** | curl could not connect to port 80 | Restarting Nginx failed |
| **Evidence** | `systemctl is-active nginx` said `inactive` | `sudo nginx -t` reported an error in the `root` directive at line 44 |
| **Cause** | The service was stopped | Missing `;` after `root /var/www/html` |
| **Fix** | `sudo systemctl start nginx` | Put the `;` back and started Nginx |
| **Proof** | `200 OK` | `200 OK` |

## What I check when a website is down
```bash
systemctl is-active nginx         # 1. is it running?
sudo ss -tlnp | grep ':80'        # 2. is it listening on port 80?
curl -I http://localhost          # 3. does it respond?
sudo nginx -t                     # 4. are the settings valid?
sudo ufw status                   # 5. is the firewall allowing it?
```

## What I learned
- One missing semicolon can stop a whole website, so I test the settings before I restart Nginx.
- An error's line number shows where the program got stuck, so I check the lines above it too.
- A fix isn't finished until I've proved it works.
