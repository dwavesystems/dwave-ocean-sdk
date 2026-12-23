.. _ocean_dwave_cli:

===
CLI
===

As part of the installation of the :ref:`dwave-ocean-sdk <ocean_source_code>` a
``dwave`` executable is installed; for example, in a virtual environment it
might be installed as ``<virtual_environment>\\Scripts\\dwave.exe``. Running
this file from your system's console opens an interactive command line interface
(CLI) that can help you set up and configure your development environment,
communicate with |cloud|_ service's compute resources, interact with your
|cloud| service's account, and other useful actions.

Run :code:`dwave --help` for information on all the CLI options.\ [#]_  For
**SDK versions >= 9.5** the CLI provided the following commands and options (see
the output in your installation for the latest):

.. code-block:: bash

    $ dwave

    Usage: dwave [OPTIONS] COMMAND [ARGS]...

      D-Wave Cloud Client interactive configuration tool.

    Options:
      --version    Show the version and exit.
      --debug      Enable debug logging.
      --trace      Enable trace-level debug logging.
      --log LEVEL  Set custom numeric or symbolic log level.
      --platform   Show the platform tags and exit.
      --help       Show this message and exit.

    Commands:
      auth     Authorize Leap access and fetch Leap/Solver API tokens.
      cache    Interact with Ocean cache.
      config   Create, update or inspect cloud client configuration file(s).
      install  Install optional non-open-source Ocean packages.
      leap     Interact with Leap API.
      ping     Ping a solver by submitting a single-qubit problem.
      region   Get available regions.
      sample   Submit Ising-formulated problem and return samples.
      setup    Setup optional Ocean packages and configuration file(s).
      solvers  Get solver details.
      upload   Multipart problem upload with cold restart support.

.. note:: If you work in a Bash shell and want command completion for ``dwave``,
    add

    .. code-block:: bash

        eval "$(_DWAVE_COMPLETE=source <path>/dwave)"

    to your shell's ``.bashrc`` configuration file, where ``<path>`` is the
    absolute path to the installed ``dwave`` executable, for example,
    ``/home/Mary/my-quantum-app/env/bin``.

Below are shown example sessions for some of the commands:

*   :ref:`cli_example_auth_leap`
*   :ref:`cli_example_setup`
*   :ref:`cli_example_config`
*   :ref:`cli_example_ping`
*   :ref:`cli_example_solvers`

.. _cli_example_auth_leap:

Leap
====

The :code:`dwave auth` and :code:`dwave leap` commands enable Ocean to access
and interact with your |cloud|_ service's account.

For example, in your developer environment (e.g., a Python
:std:doc:`virtual environment <python:library/venv>` or a
`GitHub Codespaces <https://docs.github.com/codespaces>`_ *codespace*), you can
authorize Ocean's access to your Leap account, using the secure
`OAuth 2.0 <https://oauth.net/2/>`_ code exchange, by running one of the
following Ocean CLI commands from your terminal.

.. include:: ../shared/authorization.rst
                :start-after: start_local_system
                :end-before: end_local_system

.. doctest::
    :skipif: True

    dwave auth login

.. include:: ../shared/authorization.rst
    :start-after: start_cloud_system
    :end-before: end_cloud_system

.. doctest::
    :skipif: True

    dwave auth login --oob

With Ocean now authorized to access your |cloud| service's account, you can
create a :ref:`dwave-cloud-client <index_cloud>`
:ref:`configuration file <sapi_access_config_files>` to manage your Solver API
(:term:`SAPI`) access with the SAPI token retrieved from your account as shown
in the :ref:`cli_example_config` command.

.. _cli_example_setup:

Setup
=====

The :code:`dwave setup` command optionally installs non-open-source packages and
configures your environment.

The output shown below includes the interactive prompts and placeholder replies
for a full setup. The :code:`--auth` authorizes Ocean to
:ref:`access your Leap account <cli_example_auth_leap>` to fetch your SAPI token.

.. cli_example_setup_start

.. code-block:: bash

    $ dwave setup --auth

    Optionally install non-open-source packages and configure your environment.

    Do you want to select non-open-source packages to install (y/n)? [y]: ↵

    D-Wave Problem Inspector
    This tool visualizes problems submitted to the quantum computer and the results returned.
    This package is available under the D-Wave EULA license.
    The terms of the license are available online: https://docs.dwavequantum.com/en/latest/licenses.html
    Install (y/n)? [y]: ↵
    Installing: D-Wave Problem Inspector
    Successfully installed D-Wave Problem Inspector.

    Authorizing Leap access.

    Creating the D-Wave configuration file.

    Using the simplified configuration flow.
    Try 'dwave config create --full' for more options.

    Creating new configuration file: /home/jane/.config/dwave/dwave.conf
    Updating existing profile: defaults
    Fetched SAPI token for project 'My-Proj' (ABC) from Leap API.
    Configuration saved.

.. cli_example_setup_end

.. _cli_example_config:

Configure
=========

The :code:`dwave config` command configures your environment.

The output shown below is for a development environment where the user has first
enabled Ocean's :ref:`Leap access <cli_example_auth_leap>`.

.. cli_example_config_start

.. code-block:: bash

    $ dwave config create --auto-token
    Using the simplified configuration flow.
    Try 'dwave config create --full' for more options.

    Creating new configuration file: /home/jane/.config/dwave/dwave.conf
    Updating existing profile: defaults
    Fetched SAPI token for project 'ABC' (ABC) from Leap API.
    Configuration saved.

.. cli_example_config_end

.. _cli_example_ping:

Ping
====

The :code:`dwave ping` command tests communications with the quantum computer
configured using the :code:`dwave setup` or :code:`dwave config` commands.

.. cli_example_ping_start

The example below, for a Bash Unix shell, pings only QPU solvers.

.. code-block:: bash

    $ dwave ping --client qpu
    Using endpoint: https://cloud.dwavesys.com/sapi
    Using solver: Advantage2_system1
    Submitted problem ID: 34f773f7-77dc-7fa5-a7d5-7e397d90fc4a

    Wall clock time:
     * Solver definition fetch: 1888.499 ms
     * Problem submit and results fetch: 1038.042 ms
     * Total: 2926.541 ms

    QPU timing:
     * post_processing_overhead_time = 307.0 us
     * qpu_access_overhead_time = 1185.96 us
     * qpu_access_time = 10995.04 us
     * qpu_anneal_time_per_sample = 20.0 us
     * qpu_delay_time_per_sample = 20.54 us
     * qpu_programming_time = 10756.1 us
     * qpu_readout_time_per_sample = 198.4 us
     * qpu_sampling_time = 238.94 us
     * total_post_processing_time = 307.0 us

.. cli_example_ping_end

.. _cli_example_solvers:

Solvers
=======

The :code:`dwave solvers` command queries which |cloud| service compute
resources are currently available to your account.

.. cli_example_solvers_start

.. code-block:: bash

    $ dwave solvers --list --all
    stride_hybrid_solver
    hybrid_binary_quadratic_model
    hybrid_discrete_quadratic_model
    hybrid_constrained_quadratic_model
    Advantage_system6
    Advantage2_system1

.. cli_example_solvers_end

The example below lists which |cloud| service compute resources are currently
available to your account in a particular region (North America East).

.. code-block:: bash

    $ dwave solvers --region na-east-1 --list --all
    Advantage2_system4
    Advantage2_research2


.. [#] Below are some examples of using the :code:`--help` option to see
    documentation at different levels of commands and options (produced on SDK
    version 6.6.0).

    *   See all CLI commands::

            $ dwave --help
            Usage: dwave [OPTIONS] COMMAND [ARGS]...

                D-Wave Cloud Client interactive configuration tool.

            Options:
                --version    Show the version and exit.

            ... <Snipped above for brevity>

            Commands:
                auth     Authorize Leap access and fetch Leap/Solver API tokens.
                cache    Interact with Ocean cache.
                config   Create, update or inspect cloud client configuration file(s).
                install  Install optional non-open-source Ocean packages.
                leap     Interact with Leap API.
                ping     Ping a solver by submitting a single-qubit problem.
                ... <Snipped here due to length>

    *   See help on a particular CLI command::

            $ dwave auth --help
            Usage: dwave auth [OPTIONS] COMMAND [ARGS]...

            Authorize Leap access and fetch Leap/Solver API tokens.

            Options:
                --help  Show this message and exit.

            Commands:
                get      Fetch Leap API token.
                login    Authorize Ocean to access Leap API on user's behalf.
                refresh  Refresh Leap API access token.
                revoke   Revoke access and/or refresh token(s) for Leap API.

    *   See the options available to a particular CLI command::

            $ dwave auth login --help
            Usage: dwave auth login [OPTIONS]

            Authorize Ocean to access Leap API on user's behalf.

            Options:
                -p, --profile TEXT      Connection profile (section) name
                -f, --config-file FILE  Configuration file path
                --oob                   Run OAuth 2.0 Authorization Code flow out-of-band,
                                        without the use of locally hosted redirect URL.
                --skip-valid            Skip authorization if access token is valid, or it
                                        can be refreshed.
                --help                  Show this message and exit.