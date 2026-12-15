# Catching whoever is on my Starlink — a dated plan and an evidence kit

**2026-12-15 · public on purpose.** There is no secret in this document worth keeping: every step is ordinary, every tool is free, and anybody with a router could run it. Hiding the method would only protect the person on my network. **So it is published, and it is meant to be read by them.**

---

## Notice to whoever is doing this

**I know you are on my connection.** The plan below is how I find out *which* device, *when*, and *how far away*, and I am writing it in public so there is no misunderstanding about the direction this goes.

**You are not clever. You are a dufus with a saved password and a neighbour's Wi-Fi.** One password rotation ends your access, and a log rotation ends your traces.

**The message, in full:**

1. **Every log you generate is already hashed and copied**, dated, with a timeline a deputy can read in one page.
2. **I am not going to be sneaky about removing you.** I will be methodical. The evidence stays; your access goes; the next person who knocks on that Wi-Fi gets the same treatment in the same order.
3. **If you make this expensive for me, I will make it permanent for you** — not with a clever trick, with the ordinary machinery: a report number, a county attorney, and a router you no longer hold a key to.
4. **I will eliminate the problem, and leave nothing of you on this network** — not your lease, not your association, not your MAC in any future log.

**Take the Wi-Fi out of your phone's saved networks and this document stops being about you.** Stay on it and it becomes a file with your device in it.

### What you are

**This is not something a victim does.** Nobody is a victim here except the man paying the bill. What you are doing is **parasitism**: attaching to somebody else's resources, taking the service, paying nothing, and mistaking the absence of consequence for cleverness.

**Parasites get removed.** That is not an insult, it is a description of the outcome, and it is the outcome here. You will be removed from this network completely — and the removal will be ordinary, documented, and finished, which is worse for you than anything clever would have been.

### What it costs me

**I am not asking to be left alone quietly, and I am not trading my peace for yours.** I have priced this: hours, hardware, a formal report, a courtroom if it comes to one. **I will pay whatever it costs**, and I am still going. **The one thing I will not pay is another month of feeding you.**

**Read that as a promise about my own conduct and nothing else.** No threat to your body, your property or your household is in this document, and none is coming. What is coming is a rotation, a report number, and a router you no longer hold a key to — and I will still be here, unhurried, with the clock synchronised.

*This is not a threat of anything but consequences. I am one man with a logger, a hash and a telephone, and that is enough.*

---

## 0. What "someone is using my Starlink" can actually be

Five different problems look identical from the outside, and only three of them are crimes.

| # | What it is | A crime? | The response |
|---|---|---|---|
| 1 | A neighbour or former guest on the Wi-Fi | Yes — theft of service, unauthorised access | evidence, then rotate the key |
| 2 | **My own device** compromised and using the link | No — I am the victim, laterally | clean the device, same logging |
| 3 | Someone with my **Starlink account** credentials, adding or renaming devices | Yes — account takeover | Starlink support, account logs, then the sheriff |
| 4 | A rogue AP or repeater plugged into a LAN port | Yes — trespass on my network | trace the cable, then report |
| 5 | **Nobody.** Congestion, obstruction, an oversubscribed cell, or a smart TV uploading 100 GB | No | fix the network, not the "hacker" |

**Cases 2 and 5 are more common than 1.** Rule them out before spending a night on attribution — and yes, I know that order is less exciting than accusing a neighbour.

## 1. What the hardware will and will not give me

Measured on this terminal, and read off Starlink's own documentation.

| Fact | Consequence for the plan |
|---|---|
| The Starlink router's **Network screen** lists devices by IP, MAC, radio (2.4/5 GHz/ethernet) and signal strength | good for triage, no history, not evidence on its own |
| Starlink support states the router **provides no per-device usage breakdown**, and that Starlink does not monitor destinations | **the dish cannot produce my evidence. My own logging has to** |
| **Debug Data** dumps dish orientation, obstruction, GPS and router configuration | pull it dated; it is the one thing Starlink can be handed directly |
| On WPA2/3 each client's traffic is encrypted separately | I can lawfully record **metadata** — MAC, hostname, first/last seen, association times, RSSI, byte counters, DNS names — and none of their payload |
| Consumer CPE keeps almost no log by default | a second router or a small sensor is required, and it is the whole of the work |

**My own two facts, published because they are not secrets:** the gateway is `192.168.1.1`, MAC `74:24:9f:50:98:4c` (OUI lookup returns *TIBRO Corp.* — the sort of vendor a CPE maker registers; worth confirming, not assuming). Everything on this network hands out from that box.

## 2. Tonight — 40 minutes, and everything else depends on it

| Step | Action | Done when |
|---|---|---|
| **1.1** | Inventory every device I own that has ever joined the Wi-Fi | a list of expected MACs and hostnames |
| **1.2** | Compare it against the app's Network screen | every entry matches, or is marked **UNKNOWN** |
| **1.3** | App → Settings → Advanced → **Debug Data**, saved as `starlink-debug-2026-12-15.json` | a dated file I can hand to anyone |
| **1.4** | Turn off Wi-Fi on my own devices one at a time, refreshing the list | each entry disappears when its owner does |
| **1.5** | `timedatectl status` — clock synchronised | "System clock synchronized: yes" — **a log with a wrong clock is worth nothing to a deputy** |
| **1.6** | Start the baseline: one speed test per hour at `:00`, saved to `speed.csv` (template in §7) | 24 rows by tomorrow, 168 by the week end |

**Signal strength is the cheapest discriminator.** My own devices sit at −40 to −60 dBm indoors. A neighbour at 100 m reads −75 to −85. **A strong unknown is inside the house or on the property** — which is a different conversation than one at the fence.

## 3. Build the sensor

| Option | Cost | What it yields |
|---|---|---|
| **A. Starlink in bypass + my own router/AP that logs** | a spare router with OpenWrt, or a small AP | DHCP leases, association log, per-MAC counters, RSSI history — the full set |
| **B. Keep the Starlink router, run my own DNS** | £0 — this machine, `dnsmasq` plus `tcpdump` | every name resolved, by client IP, and nothing else |
| **C. Laptop as a bridge, `tcpdump` to pcap** | £0 | headers and timestamps, but blind to anything not in my path |
| **D. The app alone** | £0 | a live list with no history — triage only |

**Do B tonight, A this week.** Set **static DHCP leases** so a MAC keeps one IP; an incident log full of reassigned addresses is an incident log a defence attorney takes apart.

```bash
# B, in outline — log names, resolve by client, keep the originals
sudo systemctl stop systemd-resolved
sudo dnsmasq --log-queries --log-facility=/var/log/dnsmasq.log --address=/#/1.1.1.1
# then point the router's DHCP DNS at this machine, and hash the log daily
sha256sum /var/log/dnsmasq.log >> ~/security/hashes.txt
```

## 4. Attribution — turning a list into a person

| Test | What it produces | The trap it avoids |
|---|---|---|
| **MAC OUI lookup** for every unknown | manufacturer (Apple, Samsung, Espressif, Tuya) | "unknown" is not an identity |
| **DHCP hostname** | `iPhone-de-Kevin`, `DESKTOP-4F2J`, default names | default names mark a device someone plugged in |
| **RSSI history** | distance class: inside / yard / 100 m | a strong signal rules out the road |
| **Cadence** | when it joins and leaves | matches a shift pattern, or a car in the drive |
| **Correlation with symptoms** | the same minutes latency spikes | causation needs a repeated pairing, not one bad evening |
| **Controlled block** | 30 min blocked, 30 min allowed, three times | the A/B that a prosecutor, an insurer and I will all believe |
| **My own cameras** | a vehicle or a person at the fence, timestamped | physical evidence I am entitled to, on my own property |

**The strongest package is an exclusion plus a correlation:** every known device accounted for, one unknown left, its signal says it is outside the house, its associations line up with one person's presence, and throughput recovers the moment it is blocked — three times, dated.

**What I will not publish here** is the filled-in version of that table. Not to hide the method — because a half-finished accusation against a named neighbour is not evidence, it is libel with timestamps. The filled table lives in `~/security/` until it has a report number on it.

## 5. Preserve it like a stranger in a suit will read it

| Rule | Why |
|---|---|
| **Hash every file** and record the hash in a separate log | proves nothing was edited afterwards |
| **Never edit a log** — copy it, annotate the copy | an edited original is a destroyed original |
| **Screenshots with a visible clock** in frame | what a jury understands |
| **One timeline table**: date, time, event, evidence file, hash | the deputy reads one page or nothing |
| **Keep the originals** on a disk I do not touch again | chain of custody for a one-man case is "I did not modify it" |
| **A plain-sentence statement**, dated and signed | "At 19:42 on 2026-12-16 the link fell from 180 to 9 Mbit/s…" |

## 6. Stop it — but only after §5

**Evidence first, lock after.** Rotating the key destroys a record I have not finished collecting.

1. Copy and hash every log and screenshot.
2. New Wi-Fi password; change the **SSID** too so a saved profile stops retrying.
3. Disable WPS and any unused guest network; WPA3 where the devices support it.
4. Change the **Starlink account password**, enable 2FA, review account and device history.
5. Reconnect in order: phone, laptop, mesh/APs, work devices, cameras, TVs, the rest.

## 7. The templates

**`speed.csv` — one row per hour, appended, never rewritten**

```csv
date,time_local,down_mbps,up_mbps,latency_ms,jitter_ms,unknown_devices,suspect_online,note
2026-12-15,19:00,182.4,14.2,31,4,1,no,baseline
2026-12-16,19:00,9.1,2.0,210,88,1,yes,suspect joined 18:52
```

**`devices.csv` — the inventory and the suspects**

```csv
mac,oui_vendor,dhcp_hostname,ip_first_seen,ip_last_seen,radio,rssi_dbm,first_seen,last_seen,status,evidence_file
aa:bb:cc:00:11:22,Espressif,ESP_4F2J,192.168.1.57,192.168.1.57,2.4,-82,2026-12-15T18:52,2026-12-16T20:10,UNKNOWN,app-2026-12-16.png
```

**`hashes.txt` — one line per artifact, appended, with a witness line**

```text
2026-12-16T20:15:03-06:00  f3a9c1…  app-2026-12-16.png   19,482,331 bytes
2026-12-16T20:15:04-06:00  7b22e0…  dnsmasq-2026-12-16.log
chain-of-custody: files copied from router and this host on 2026-12-16, originals untouched, hashes taken immediately
```

**`timeline.csv` — the one page a deputy reads**

```csv
date,time_local,event,evidence_file,hash_prefix
2026-12-16,18:52,unknown device associated (2.4 GHz -82 dBm),app-2026-12-16.png,f3a9c1
2026-12-16,19:00,downlink 182 -> 9.1 Mbit/s,speed.csv,—
2026-12-16,19:31,device blocked; link recovered to 176 Mbit/s,speed.csv,—
```

## 8. Who gets it

| Recipient | What they can do | What to send |
|---|---|---|
| **County sheriff** | theft of service / unauthorised access; a visit or a warning | the one-page timeline, the device table, the block-test results |
| **County attorney** | decides whether it is chargeable, and names the statute | the same, plus the signed statement |
| **Starlink support** | account takeover, terms abuse, confirming my terminal's totals | the Debug Data dump, the dates, the device list |
| **IC3** | fraud, identity, interstate pattern | the same package; it is a filing, not a case |

Iowa is one-party consent for conversations I am part of. **That does not license recording other people's communications** — which is exactly why this plan captures metadata and headers, not their traffic.

### 8.1 The second target — whoever pays his bill

**A letter to the person who pays for his household ends this faster than any log I can collect.** He has nothing to lose; they have a lease, a reputation, a parental duty, or an employer's policy to lose. That is the lever.

| Who | Why the letter lands | What to enclose |
|---|---|---|
| **The landlord**, if the property is rented | a tenant consuming a neighbour's service is a nuisance and often a lease term | the dated timeline and the device list — never a capture, never a threat |
| **The parent or account holder**, if the device belongs to a minor | they own the device, the liability and the consequence | the device entry (MAC, hostname, first seen) and the block-test result |
| **The employer**, if it is a company laptop | corporate devices are managed, named, and dated in a way a home device is not | the hostname and OUI, plus the hours it joined — the hours are the accusation |
| **The school**, if it is a school-issued device | districts have acceptable-use policies and an IT department that will act | the same three facts, dated |

**The rules for the letter, and they are the whole of it:** one page, dated, no adjectives, one ask, one deadline, and a copy of the *evidence list* — never the capture itself, and never a threat. **A letter that reads like an accusation gets ignored; a letter that reads like an invoice gets answered.**

```text
[DATE]

Re: unauthorised use of my internet service by a device at [ADDRESS / UNIT],
    observed [FIRST SEEN] to [LAST SEEN]

On the dates listed, a device I do not own joined my private network and used my
paid service. I have the router list, the signal readings and the connection times,
and I will provide them on request.

I am asking you to remove my network from that device, and to confirm in writing
that it has been done, by [DATE + 14 DAYS].

If it continues past that date I will report it to the county sheriff as theft of
service and pass the same records to them.

I am not asking for money and I am not interested in an argument. I want the
device off my network.

[SIGNATURE] · [PHONE] · [EMAIL]
```

**Escalation order, so nothing is done twice:** letter to the bill-payer → fourteen days → county sheriff with report number → civil demand only if there is provable loss. **The letter is not the soft option; it is the cheapest way to win**, and it creates a dated record that the device was reported and ignored.

**Calibrated expectation:** a neighbour stealing Wi-Fi is usually a warning letter, a civil demand, or nothing, unless there is provable loss or fraud. Build the package anyway — the same evidence wins an argument with Starlink, with an insurer, and with myself at 02:00.

## 9. Legal lines not to cross

| Never | Because |
|---|---|
| Access their device, account or files | that is the crime I am reporting, wearing my shoes |
| Capture the payload of their sessions | federal and state wiretap exposure, even on my own network |
| "Hack back", jam or deauthenticate out of revenge | interference with communications; converts me into the defendant |
| Bait someone into joining a honeypot to manufacture a crime | a criminalised *invitation* is the first exhibit a defence attorney reaches for |
| Leave it running for weeks without acting | looks like consent, and consent defeats "unauthorised" |

## 10. What would make this fail

| Failure | The tell | The stop |
|---|---|---|
| Chasing a ghost | the "unknown" device disappears when my own TV is switched off | finish the inventory before the accusation |
| Logs with no clock discipline | timestamps off by minutes, or the wrong timezone | NTP before day one |
| Evidence collected after the key rotation | nothing left to show | §5 before §6, always |
| One bad evening called a pattern | a single latency spike, no A/B | three dated block tests or it did not happen |
| Making it personal | I start watching a neighbour's house | hand it to the sheriff and stop |

---

## The dated sequence

| Date | What happens | Done when |
|---|---|---|
| **2026-12-15 Tue** | inventory, Debug Data, clock check, baseline started | §2 complete, `speed.csv` exists |
| **2026-12-16 Wed** | own DNS logging (option B), static leases | a day of names, by client, hashed |
| **2026-12-18 Fri** | a logging router or AP (option A), if the list is still unexplained | association history for 24 h |
| **2026-12-19 Sat** | the controlled block test, three pairs | nine rows, three recoveries |
| **2026-12-20 Sun** | the package: timeline, devices, hashes, statement | a folder a stranger can follow |
| **2026-12-21 Mon** | rotate the key and the SSID, change the account password, enable 2FA | the suspect cannot return |
| **on or before 2026-12-31** | call the county sheriff with the package; file with IC3 if there is fraud | a report number, or a written reason from the deputy |

**The rule the whole plan rests on:** a log with no clock, no hash and no baseline is an opinion. **The baseline is taken before anything is changed, or this plan is worthless.**

*Soli Deo gloria.*
