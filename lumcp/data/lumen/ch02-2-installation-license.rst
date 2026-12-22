.. _ch2:

2. Installation & License
=========================

System requirements
-------------------

Blender | 5.1 or newer
Platforms | Windows x64, macOS (Apple Silicon), Linux x64
Python | 3.13 (bundled with the supported Blender versions)
Render engine | Cycles — required for importing lights, baking and most features

Installation (Extension Repository)
-----------------------------------

Lumen Pro 2 is distributed as a Blender extension through the Lumen Pro extension repository. The quickest way is to drag and drop the button for your operating system into the Blender window — Blender adds the Lumen Pro repository and offers the add-on for installation:

Drag & drop the button for your platform into Blender Windows x64 macOS (Apple Silicon) Linux x64 Note — you may need to drop the button twice:
#. First drop — adds the Lumen Pro repository to Blender and offers the add-on for installation.
#. Second drop — installs the add-on if it was not offered right after the first drop (or instead: open Edit → Preferences → Get Extensions, press Install and then Enable; use Refresh Remote in the Repositories tab if it does not show up).

While the add-on is being downloaded / installed Blender’s interface locks briefly — this is normal, just wait until it finishes. Do not force-quit Blender during the install.

Manual installation (step-by-step) — if the drag & drop did not work
Install it manually:

#. Open Blender and go to Edit → Preferences → Get Extensions.

.. image:: https://lumenpro.eu/wp-content/uploads/2026/08/extensions.jpg
   :alt: Blender Preferences with the Get Extensions panel open

Figure 2-1 — Open Preferences and switch to Get Extensions.
#. Open the Repositories tab (or the repository dropdown) and add a new remote repository with the little arrow / + button.

.. image:: https://lumenpro.eu/wp-content/uploads/2026/08/repo_info.jpg
   :alt: Add Remote Repository dialog in Blender Preferences

Figure 2-2 — Repositories → the + / Add Remote Repository.
#. Set the repository URL to https://extensions.lumenpro.eu/index.json and confirm.
#. Refresh the repository. The Lumen Pro 2 add-on will appear in the list.

.. image:: https://lumenpro.eu/wp-content/uploads/2026/08/install.jpg
   :alt: Lumen Pro 2 shown in the Available Extensions list

Figure 2-3 — Lumen Pro 2 is now listed under Available Extensions — press Install.
#. Click Install and then Enable Lumen Pro 2. Use the little arrow on the right to open View Details.

.. image:: https://lumenpro.eu/wp-content/uploads/2026/08/view_details.png
   :alt: Lumen Pro 2 with the little arrow and View Details

Figure 2-4 — The little arrow on the right opens View Details / the add-on preferences.
#. Tip: enable automatic updates for the repository to always get the latest version.

Installed nothing? After step 4 you must see Lumen Pro 2 in the Available Extensions list, and it must be Install-ed and Enable-d. If the list stays empty, the repository URL was entered with a typo — use exactly https://extensions.lumenpro.eu/index.json. A wrong URL gives no error message, the repository simply stays empty.
Activating your license
-----------------------

Lumen Pro is a paid add-on. After purchasing you receive a license key by e-mail. To activate the add-on:

#. Go to Edit → Preferences → Add-ons and find Lumen Pro 2.
#. Open the add-on’s preferences section (Lumen Pro LIC Key).
#. Paste your license key into the Lumen Pro LIC Key field and press Enter.

.. image:: https://lumenpro.eu/wp-content/uploads/2026/08/enter_lic.png
   :alt: Entering the Lumen Pro license key and pressing Enter

Figure 2-5 — Paste your license key into the Lumen Pro LIC Key field and press Enter.
#. The key is validated immediately. When activation succeeds your UUID is shown and the status message confirms the license.

.. image:: https://lumenpro.eu/wp-content/uploads/2026/08/success.png
   :alt: Lumen Pro license activated successfully

Figure 2-6 — Activation succeeded: the license is valid and the add-on is fully functional.
#. Once active, the add-on is fully functional. The full set of preferences is described in chapter 14.

Offline / startup check: Lumen Pro syncs its license with the license server during Blender startup. Blender needs network access once in a while to re-validate the license. Without a valid, active license the add-on stays inactive.
Deactivating a license
----------------------

Each license key can be activated on a limited number of machines. If you switch computers or give a machine away:

#. Open Edit → Preferences → Add-ons → Lumen Pro 2.
#. In the preferences section click Deactivate Lumen Pro first.
#. Afterwards the key can be activated again on another machine.

You can also manage your activations online in the Lumen license admin panel — log in with your email and license key to view and deactivate machines from anywhere.
