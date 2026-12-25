let r = import "registry.ncl" in
{
  id = "TOPIC:ssh",

  concepts = {
    ssh_keys = {
      id = "CONCEPT@TOPIC:ssh//ssh_keys",
      key = "ssh_keys",
      kind = "concept",
      target = "ssh-keys",
      title = "SSH keys",
      question = "Which key belongs on the VM?",
      definition = m%"
        Your laptop uses a private key to prove your identity.
        The VM checks that proof against public keys registered for the remote account.
        Only the public half (usually a file ending in `.pub`) belongs in the VM setup.
        Keep the private key and passphrase on your laptop.
      "%,
    },
  },

  tools = {
    ssh = {
      id = "TOOL@TOPIC:ssh//ssh",
      key = "ssh",
      kind = "tool",
      course_term = true,
      title = "SSH",
      definition = m%"
        Secure Shell (SSH) is a protocol for authenticated, encrypted connections to remote machines.
        The ssh client can open a remote shell or run a single command.
      "%,
    },
  },

  article = {
    title = "SSH access to the lab VM",
    footer = false,
    sections = [
      concepts.ssh_keys,
      {
        title = "Permission denied (publickey)",
        introduction = m%"
          The SSH server did not accept a key for the requested account.
          This happens before you can access files in the lab directory.

          On your **laptop**, in any directory, replace `lab-vm` with the alias from your connection instructions.
          If your original command used options such as `-F`, `-p` or `-i`, keep them and add `-G` before the destination.

          ```sh
          ssh -G lab-vm
          ```

          This prints the effective client settings without logging in.
        "%,
        examples = [
          {
            body = m%"
          Look for lines like these.

          ```text
          user student
          hostname 127.0.0.1
          port 2222
          identityfile ~/.ssh/lab_key
          ```
        "%
          }
        ],
        body = m%"
          1. Compare `hostname`, `port` and `user` with your VM instructions.
             If you see your laptop username instead of `student`, check the alias and which SSH configuration file you used.
          2. Look through all `identityfile` entries for the private key matching the public key used to prepare this VM.
             These are candidates.
             The list cannot tell you which key the server accepted or whether the files exist.
          3. Correct mismatched settings, repeat the check and retry the original connection.
             If everything matches and login still fails, ask the TA to confirm which public key was registered for your account.
             Share the error and the checks you tried, keeping private keys, passphrases and full configuration output out of messages.

          [Back to symptoms](README.md#symptoms)
        "%,
      },
      tools.ssh,
    ],
  },
}
