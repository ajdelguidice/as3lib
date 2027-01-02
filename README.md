# as3lib

A partial implementation of ActionScript 3 and the Adobe Flash api in python. This project is meant as a way to make porting applications easier, not an interpreter or Flash Player runtime. If you need one of those, consider using <a href="https://ruffle.rs">ruffle</a> instead.

This project is currently developed by one person. I am always open to contributions if you are interested (no AI please, this is a hobby project).

## Requirements

> <a href="https://pypi.org/project/Pillow">Pillow</a>
> <br><a href="https://pypi.org/project/tkhtmlview">tkhtmlview</a>
> <br><a href="https://pypi.org/project/tomli/">tomli</a> (python < 3.11)
> <br><a href="https://pypi.org/project/as3lib-miniAMF/">as3lib-miniAMF</a>

## Usage

For applications that are contained in a single script (not including its dependencies), initialisation should be done like this:
```
import as3lib

...  # Code goes here

if __name__ == '__main__':
    as3lib.Main()
```
Doing this will call the script's entry point (EX: a script with name "example.py" has an entry point of "example") and start the GUI event loop if the application needs it.

The entry point stuff and everything related to actually starting the application will be changed in the future to hopefully require less boiler plate. This is only a temporary way to do things.

## Notes

- Versioning of this library is a little bit weird up until version 12 because the X.Y.Z format was being used. The versioning notation has since dropped the X.Y part because they were never used. All documentation and references use the new notation even for older releases.
- Some stuff will be impossible to implement in python because <a href="https://docs.python.org/3/glossary.html#term-global-interpreter-lock">python is a fish</a>.
- Anything that was originally named "global" in Flash has been renamed to "global_" because global is a keyword in python.
- Undocumented things can not be implemented unless I am informed about them.
- Versions of this library before 6 are broken on windows because I did not have a proper test setup at that time.
- Darwin (MacOS) is completely untested as I do not have an apple device to test on.
- interface_tk is a testing module, it does not function like actionscript and is only there to work things out. Do not expect consistency between versions and do not expect it to be kept around.

## Notes on the Graphical Toolkit

This project is currently transitioning to a different graphical toolkit (most of the graphical components aren't implemented yet so it shouldn't matter anyway) so library internals will change drastically and things may be slightly broken until the transition is finished. Tk/Tcl (the current toolkit) was just inadequet for this usecase. The two toolkit being considered are Qt6 (PySide6) and Gtk4 (PyGObject).

Graphical toolkit switching MUST be done before importing this library and currently can only be done by editing as3lib.toml directly.

## Config Files

<b>&lt;library-directory&gt;/as3lib.toml</b> - This library's config file. This includes mm.cfg. Old config files will only be migrated if this file does not exist or if "migrateOldConfig" is set to true. Setting "migrateOldConfig" to true will overwrite the values in this config file with the ones found in the old config files.

<b>&lt;library-directory&gt;/mm.cfg</b> - Migration path for Adobe Flash Player <a href="https://web.archive.org/web/20180227100916/helpx.adobe.com/flash-player/kb/configure-debugger-version-flash-player.html">mm.cfg</a>. Only used on first run or if "migrateOldConfig" is true in as3lib.toml.

<b><u>DEPRECATED</u> &lt;library-directory&gt;/as3lib.cfg</b> - The config file used by version 11.

<b><u>DEPRECATED</u> &lt;library-directory&gt;/wayland.cfg</b> - Generated on versions before 11 to hold the values that weren't fetched automatically on wayland (linux).

## License

as3lib is licensed under the <a href="https://opensource.org/license/MIT">MIT License</a>, however some parts are under a different license. These are:
- as3lib/tests. Most of these tests are based on tests from <a href="https://github.com/ruffle-rs/ruffle">ruffle</a> and are only modified to make them run in python. They are under their original license (Apache 2.0 or MIT) which is located in [otherlicenses/LICENSE-ruffle.md](otherlicenses/LICENSE-ruffle.md)
