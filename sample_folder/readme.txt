This file lives in sample_folder on the host.
It is mounted into the container at /app/sample_folder.

Try this:
  - Edit this file on the host
  - Exec into the container and read it:
      docker exec -it class27-web bash
      cat /app/sample_folder/readme.txt

You will see your changes instantly — no rebuild needed.
That is the power of a bind mount volume.
