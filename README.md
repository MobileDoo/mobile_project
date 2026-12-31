# Mobile Projects

![Odoo 18.0](https://img.shields.io/badge/Odoo-18.0-714B67) ![License LGPL-3](https://img.shields.io/badge/license-LGPL--3-blue) ![Version 18.0.1.0.1](https://img.shields.io/badge/version-18.0.1.0.1-informational)

> My tasks in the MobileDoo app: a timer that logs the time spent, and done in one tap.

Odoo 18 addon of [MobileDoo](https://github.com/MobileDoo) (`mobile_project`).

## Overview

My tasks in the MobileDoo app: what to do, for which customer, by when. A timer logs the time spent as an ordinary timesheet line, and a
task is done in one tap.

## Features

- **My tasks**: open tasks assigned to the user, by deadline then priority, searchable by task, project or customer.
- **Timer**: *Start the timer* on a task, *Stop and log the time* writes a timesheet line (one minute at least) with the user's rights,
  so the project's hours, the timesheets on the web and the invoicing of time follow as usual. One timer per user: starting another
  task stops and logs the running one first. The timer runs on the server, so it keeps counting when the phone is off.
- **Done** closes the task (and stops its timer first).
- Hours shown as 02:30, as on the web, not 2.5.
- Odoo Community has no task timer (Enterprise's `timer` module does it): the app gives one to Community too.
- Home tile *My tasks* and bottom tab *Tasks*.

## Requirements

| | |
|---|---|
| Odoo | 18.0 (Community or Enterprise) |
| Odoo modules | `hr_timesheet` |
| MobileDoo addons | [`mobile_connector`](https://github.com/MobileDoo/mobile_connector/tree/18.0) (same branch) |
| Client | the [MobileDoo](https://github.com/MobileDoo) app for Android and iPhone |

This branch targets **Odoo 18** only; use the branch of your Odoo version.

## Installation

```bash
git clone --branch 18.0 https://github.com/MobileDoo/mobile_project.git
git clone --branch 18.0 https://github.com/MobileDoo/mobile_connector.git
# add the cloned folders to addons_path in odoo.conf, then:
odoo -d <database> -i mobile_project --stop-after-init
```

The addon is the `mobile_project/` folder at the root of the repository, so the repository folder itself can go on `addons_path`.

`auto_install` is set: Odoo installs `mobile_project` by itself as soon as all its dependencies are installed, so putting the folders on `addons_path` and updating the Apps list is enough.

To upgrade after pulling a newer version: `odoo -d <database> -u mobile_project --stop-after-init`.

### Full installation guide

Step by step, from the modules to the phones: server configuration, rights, home screens per role, push notifications and an acceptance checklist. [Installation guide](https://mobiledoo.pages.dev/install/) ([PDF](https://mobiledoo.pages.dev/install/MobileDoo-00-Installation-Guide.pdf)), also in Vietnamese: [Hướng dẫn cài đặt](https://mobiledoo.pages.dev/install/vi/).

### User guide

How each person uses the app day to day, one chapter per role (employees, managers, salespeople, warehouse, drivers, field service, factory). For `mobile_project`, read chapter **3.7 Field technicians and consultants**: [User guide](https://mobiledoo.pages.dev/guide/#s3-7) ([PDF](https://mobiledoo.pages.dev/guide/MobileDoo-User-Guide.pdf)), also in Vietnamese: [Hướng dẫn sử dụng](https://mobiledoo.pages.dev/guide/vi/) ([PDF](https://mobiledoo.pages.dev/guide/MobileDoo-Huong-dan-su-dung.pdf)).

### Video guides

Short videos of the web and the mobile app, with English and Vietnamese subtitles, in the YouTube playlist [MobileDoo User guide](https://www.youtube.com/watch?v=KxSjWSjO9VM&list=PLKy9BYKGzR5w).

## Get the app and the guides

| Android | iPhone | Video guides | User guide |
|---|---|---|---|
| ![QR code of MobileDoo on Google Play](mobile_project/static/description/google-play-qr.png) | ![QR code of MobileDoo on the App Store](mobile_project/static/description/app-store-qr.png) | ![QR code of the video guides on YouTube](mobile_project/static/description/youtube-qr.png) | ![QR code of the MobileDoo user guide](mobile_project/static/description/user-guide-qr.png) |
| [MobileDoo on Google Play](https://play.google.com/store/apps/details?id=com.mobiledoo&hl=en) | [MobileDoo on the App Store](https://apps.apple.com/app/id6825443302) | [Playlist on YouTube](https://www.youtube.com/watch?v=KxSjWSjO9VM&list=PLKy9BYKGzR5w) | [User guide](https://mobiledoo.pages.dev/guide/) |

Scan a code with the camera of the phone, or open its link.

Open the app, scan the QR code of *Settings › Mobile* in Odoo (or type the server address) and sign in with your Odoo account.

## How it works

| Piece | Technical detail |
|---|---|
| Record service | `tasks` on `project.task`: scope `mine` (capability `view`) |
| Services | `mobile.task.service`; model `mobile.timesheet.timer` (one per user) |
| Routes | Generic `/records/tasks/*`; the record carries `timer_start` when the user's timer runs on it |

### Capabilities

| Capability | Granted when |
|---|---|
| `view` | member of `project.group_project_user` with read access to `project.task` |
| `log` | member of `hr_timesheet.group_hr_timesheet_user` (without it the timer is not offered) |

## Security

`mobile.timesheet.timer` has a record rule: a user only sees and stops their own timer. Timesheet lines are written as the signed-in
user, with Odoo's access rights and record rules.

## Extending

Change the list with `_mobile_domain(scope, params)` and the buttons with `_mobile_buttons(record, buttons)`.

## Contributing

Issues and pull requests are welcome. Open pull requests against the branch of the Odoo version you are fixing (this one is `18.0`) and
keep the change inside the `mobile_project/` folder.

These repositories are published from MobileDoo's development repository, which remains the source of truth. A merged pull request is
taken back there, and the branches of the other Odoo versions are updated by the maintainers, so a fix is usually welcome even if you can
only test it on one version. `README.md` and `LICENSE` are generated at each release; changes to them are not carried back.

## License

LGPL-3: see [LICENSE](LICENSE).
