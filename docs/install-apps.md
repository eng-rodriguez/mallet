# Install Mallet in the desktop apps

Mallet is a local plugin for Claude Code and GitHub Copilot. These steps use the checkout on this Mac. Keep it at the path below so the clients can find it.

```text
/Users/josue/Developer/internal/repos/mallet
```

## Claude desktop

1. Open Claude and select the **Code** tab.
2. Start a local session and enter these commands in the Claude Code prompt:

   ```text
   /plugin marketplace add /Users/josue/Developer/internal/repos/mallet
   /plugin install mallet@mallet-local
   ```

3. Start a new local Code session. Type `/mallet:` to see the available commands.

You can also register and install the plugin from a terminal with `claude plugin marketplace add /path/to/mallet` followed by `claude plugin install mallet@mallet-local`, if the Claude Code CLI is on your PATH.

## GitHub Copilot app

If you already installed `mallet@mallet-local` through Copilot CLI, open the app and look for Mallet under **Customize → Installed**. The app uses plugins configured for Copilot CLI.

To register and install this local checkout from a terminal, run:

```sh
copilot plugin marketplace add /Users/josue/Developer/internal/repos/mallet
copilot plugin install mallet@mallet-local
```

Then open the Copilot app, go to **Customize → Installed**, and check that Mallet is enabled. Start a new local session.

## Use and updates

Describe the task naturally or choose a Mallet command. See [examples](examples.md). To install the shared standing instructions on this Mac, run `python3 scripts/install-user-instructions.py` from the Mallet checkout. Existing Mallet instruction files with different content require manual review. Client settings and organization policy affect which instructions load.

Local marketplace installations use this checkout. Start a new session after changes. Other installation methods can cache a copy and may require a plugin update. The local checkout contains commits that may not yet be on GitHub, so a GitHub installation can have different contents.

The local marketplace and plugin were installed in isolated Claude Code and Copilot CLI configurations. Desktop app behavior has not yet been verified.
