# File attributes and directives

Confirm names with `chezmoi source-path` and `chezmoi target-path`. Source
names are parsed by entry type. For example, `private_dot_config/` maps to
`.config/` with group and other mode bits removed. `.tmpl` marks a file for
rendering. Read the installed version's attribute rules before combining or
renaming prefixes. [Source attributes](https://www.chezmoi.io/reference/source-state-attributes/)

| Desired behavior | Attribute and effect |
| --- | --- |
| Keep an intentionally empty file | `empty_` keeps a zero-length target |
| Set permissions | `private_`, `readonly_`, and `executable_` change target modes |
| Create a symbolic link | `symlink_` specifies a link destination in the entry contents |
| Provide a default that users can edit | `create_` creates a file when it is absent |
| Reconcile application-owned data | `modify_` runs a program with the current contents on stdin and takes desired contents from stdout |
| Remove a named target | `remove_` removes a file, link, or empty directory |
| Own a directory's complete contents | `exact_` can remove unmanaged entries below that directory |

Dropping an ordinary source entry ends its management. Inspect explicit
deletion from `remove_`, `exact_`, and `.chezmoiremove` separately and preview
the affected directory recursively. Check collisions between entries that
resolve to the same target. `.chezmoiroot` selects a source subtree and
`.chezmoiversion` declares the minimum supported version. Review the root
controls before chasing a missing or misnamed entry. [Target types](https://www.chezmoi.io/reference/target-types/) · [Special files](https://www.chezmoi.io/reference/special-files/)
