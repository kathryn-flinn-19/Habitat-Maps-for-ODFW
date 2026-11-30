# sv

Everything you need to build a Svelte project, powered by [`sv`](https://github.com/sveltejs/cli).

## Creating a project

If you're seeing this, you've probably already done this step. Congrats!

```sh
# create a new project
npx sv create my-app
```

To recreate this project with the same configuration:

```sh
# recreate this project
npx sv@1.5.0 create --template minimal --types ts --install npm frontend
```

## Adding features

Add features to your project with `sv add`:

```sh
npx sv add
```

For example, to add Tailwind CSS:

```sh
npx sv add tailwindcss
```

## Developing

Once you've created a project and installed dependencies with `npm install` (or `pnpm install` or `yarn`), start a development server:

```sh
npm run dev

# or start the server and open the app in a new browser tab
npm run dev -- --open
```

## Building

To create a production version of your app:

```sh
npm run build
```

You can preview the production build with `npm run preview`.

> To deploy your app, you may need to install an [adapter](https://svelte.dev/docs/kit/adapters) for your target environment.

## Front End

As of right now, the front end is a separate entity from the inherited codebase and requires D3.js and Svelte/SvelteKit as dependencies; these can be installed through NPM in any order:

` npm install svelte`
` npm install D3`

To launch the front end run the following commands:

```bash
cd Habitat-Maps-for-ODFW/starter_script/frontend
npm run dev
```
From there, ctrl + click on the localhost link provided in the terminal