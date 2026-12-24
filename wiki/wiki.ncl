{
  index = import "README.ncl",
  articles = [
    "devshell.ncl",
    "shell.ncl",
    "ssh.ncl",
    "containers/storage.ncl",
    "networking.ncl",
    "access.ncl",
    "testing.ncl",
    "database.ncl",
    "architecture.ncl",
    "infrastructure.ncl",
    "python.ncl",
  ],
  related = "See also",
  footer = "All concepts",
  assets = [],
} | (import "contracts.ncl").Wiki
