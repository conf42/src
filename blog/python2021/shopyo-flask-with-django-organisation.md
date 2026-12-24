# Shopyo wants to give Flask the structure Django ships with

Conf42 Blog, 2026-12-23. https://www.conf42.com/blog/python2021/shopyo-flask-with-django-organisation

In short: Abdur-Rahmaan Janhangeer (Compiler Alchemy) at Conf42 Python 2021 on Shopyo, a framework adding Django-style modules, boxes and commands to Flask

Abdur-Rahmaan Janhangeer, founder of Compiler Alchemy, a Shopyo maintainer and a member of the Python user group of Mauritius, used his Conf42 Python 2021 talk to pitch Shopyo, version 3.9.4 at the time: a framework built on Flask that borrows Django's code organisation, shareable modules and management commands while staying a Flask app underneath. His pitch is simple. Flask developers should not have to pick between flexibility and a sensible project layout.

It is a short talk by a maintainer about his own project, and it is upfront about when you should not use it.

## Why do people pick Django, and why do they pick Flask?

He starts with the Stack Overflow survey, where Flask and Django top the Python web frameworks, and with what draws people to each. Django gets you started quickly under pressure. It is mature, widely adopted in production, has a package for nearly everything (geospatial being a field where Django is often the only choice), scales in code organisation as the app grows, and has already fixed the common security holes you would otherwise rediscover yourself.

Flask gets ten lines to a running app and then stays out of your way. You pick plugins like ingredients and roll your own style. The catch, unstated but implied, is that every Flask project ends up rebuilding the same scaffolding.

## What does Shopyo add?

Shopyo's answer is to make that scaffolding the default. A Shopyo app is a set of modules, and each module looks familiar to any Django developer: static, templates and tests folders, a view, models, forms, an info.json describing the module. Even the view file is optional, so a module can exist purely for organisation. Modules can be shared between Shopyo projects, and a concept called boxes groups modules into a higher level of organisation that can also be shared.

Out of the box you also get migrations, asset management with collectstatic and a get-asset helper so the same code works in development and production, a theming system switchable from an admin panel, mail, secrets management, config profiles, an application factory, and starter fixtures for login, logout and an admin user. The part he stresses most is the project's own documentation and tests: Sphinx is set up by default, along with test fixtures, so neither gets forgotten. Commands mirror Django's: start a new project, initialise the database, run the dev server, migrate.

## Is it reliable?

The question he says people ask silently is whether a new framework is safe to bet on. Shopyo does not maintain its own middleware. It leans on Flask-Login, Flask-Admin, Flask-Migrate, Flask-WTF, SQLAlchemy and Flask-Mailman, all long-lived packages. And it tries to stay transparent: what Shopyo does is visible in app.py and can be changed.

Why not just use Django, then? Because you want the Flask ecosystem and SQLAlchemy, and more power on top of them.

## Who should use it, and who should not?

He answers the intimidating-file-tree objection himself.

> "If you want something maybe very simple, maybe this is not the project."

Abdur-Rahmaan Janhangeer said that at Conf42 Python 2021. Shopyo is aimed at Flask projects that will grow into many features and many contributors, where the Django-style layout pays for itself. A single-endpoint microservice does not need boxes.

## Who should watch

Flask developers who keep copying the same blueprint, migration and auth setup into every new project, and Django developers curious about what Flask looks like with familiar furniture.

## Related Conf42 talks

- Paolo Melchiorre on [maps with Django](https://www.conf42.com/Python_2021_Paolo_Melchiorre_Django_Web_Development_Rest_APIs_Map_GeoDjango_SpatiaLite_SQLite_PostGI), also at Conf42 Python 2021.
- Vishrut Kohli on [a production-ready task queue with Celery and Django](https://www.conf42.com/Python_2021_Vishrut_Kohli_productionready_distributed_task_queue_system_celery_django_queing), also at Conf42 Python 2021.
- Shweta Mishra on [a Python Flask API in Google Colab](https://www.conf42.com/Python_2022_Shweta_Mishra_python_flask_api_google_colab) at Conf42 Python 2022.

[Watch Abdur-Rahmaan Janhangeer's talk](https://www.conf42.com/Python_2021_AbdurRahmaan_Janhangeer_shopyo_flask)

[Watch the talk on YouTube](https://youtu.be/pvwvRi6iMds).

## Watch the talk

[Shopyo: Your Mega Flask Machine](https://www.conf42.com/Python_2021_AbdurRahmaan_Janhangeer_shopyo_flask) at Conf42 Python 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
