# How Nx generators and migrations tamed 150 Angular projects

Conf42 Blog, 2026-12-06. https://www.conf42.com/blog/devops2025/migrating-150-angular-projects-with-nx

In short: Muhammad Ahsan Ayaz of Scania at Conf42 DevOps 2025: moving a book's Angular projects into Nx, then using a migration to fix all of them at once.

Angular ships a major release every six months, which is fine for one app and a problem for a book with more than 150 example projects pinned to Angular 12. At Conf42 DevOps 2025, Muhammad Ahsan Ayaz, Software Architect at Scania and Google Developer Expert in Angular, told the story of updating his Angular Cookbook's projects for the second edition: consolidating them into Nx workspaces, writing his own Nx plugin, and then discovering the problem generators can't solve, which Nx migrations can.

It's a story talk with code, and the "what went wrong" in the title is honest. He tried things, some of them were wrong, and the fixes are the useful part.

## One repo, two workspaces, lots of cats

Muhammad compares the job to walking 150 cats at once. The book is a cookbook, so every recipe has a starting state and a solution, and his structure reflects that: one GitHub repository with two Nx workspaces, `start` and `final`, each holding chapter folders with one project per recipe, migrating the projects from Angular 12 to 16 as he moved them in.

The first snag was developer experience, for readers and for himself. Nx derives project names from the folder hierarchy, so running a recipe meant changing into a folder and typing a long name made of chapter and recipe. His goals: run everything from the repo root with `npm run serve`, and drop the chapter from the name since every recipe name is unique in each workspace. A script handled the first. The second needed a plugin.

## Generators create, executors rename

Using Nx's plugin package, he built a plugin with two halves. A generator creates the Angular application and writes a rename executor into its project configuration, recording the chapter number and app name. The executor then reads that information and renames the project with a bit of regex. Wrapped in a bash script behind `npm run create`, adding a recipe became one command with the chapter, recipe name and header title, and serving it became `npm run serve` plus the recipe name. He admits he picked creating then renaming over naming it right at creation without a strong reason, which is the kind of honesty that makes the talk worth watching.

## Consistency, then the logo changed

Next he wanted every app to look the same: a header with the title, Angular logo and info button, and a dynamic content area below. He put fonts and Material icons in the generator's `index.html` template, the layout in the `app.component.html` template, and created a shared Nx library, `ngcb-ui`, with global SCSS wired into both workspaces. Two workspaces to configure, not 150 projects.

Then Angular changed its logo. Every project had the old one hard-coded as an SVG in its template. Fixing the generator doesn't help, because generators only run when a project is created, and all 150 already existed.

## Migrations are generators for code you already have

His fix was two steps. First, a header component in the shared library, so the header lives in one place from now on. Second, an Nx migration, which runs a generator across an entire workspace after the fact and is versioned against the plugin, so it fires on upgrade. His `replace-app-toolbar` migration walks every project, finds the existing toolbar and title, swaps in the library header, and adds the import to the TypeScript file, handling both standalone components and NgModule-based apps. Run once in `start` and once in `final`, it updated every recipe in two commits.

His lessons: managing 150-plus projects is possible, no solution is perfect the first time, and it's never too late to learn the tool you were avoiding. For him that was Angular schematics, the machinery under Nx generators and executors.

## Who should watch

Anyone maintaining many similar Angular or front-end apps in one org, such as internal tools, white-label builds or training material, and teams considering Nx who want to see generators, executors and migrations used on a real problem. If you're happy with a single-app repo, it's still a good look at codemods done safely.

## Related Conf42 talks

- [Vadim Tsaregorodtsev on git submodules as a monorepo alternative](https://www.conf42.com/JavaScript_2023_Vadim_Tsaregorodtsev_git_submodules_monorepo), the other way to share code across projects.
- [Joshua Arvin Lat on pragmatic state management in React, Angular and Vue](https://www.conf42.com/JavaScript_2021_Joshua_Arvin_Lat_State_Management_React__Angular_Vuejs).
- [Edidiong Asikpo on closing the developer experience gap](https://www.conf42.com/Kube_Native_2023_Edidiong_Asikpo_closing_developer_experience_gap), DX from the platform side.

[Watch Muhammad Ahsan Ayaz's talk](https://www.conf42.com/DevOps_2025_Muhammad_Ahsan_Ayaz_angular_refactoring_projects)

[Watch the talk on YouTube](https://youtu.be/iPaNi3sqFoQ).

## Watch the talk

[From Patchwork to Picasso: Refactoring 80+ Angular projects and what went wrong](https://www.conf42.com/DevOps_2025_Muhammad_Ahsan_Ayaz_angular_refactoring_projects) at Conf42 DevOps 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
