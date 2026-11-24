<?php

if( isset( $_POST[ 'Submit' ]  ) ) {
       // Get input
      	 $target = $_REQUEST[ 'ip' ];

       // Validar que sea una IP valida (lista blanca)
       	 if( filter_var( $target, FILTER_VALIDATE_IP ) === false ) {
                $html .= "<pre>Entrada no valida. Debe ser una direccion IP.</pre>";
         }
         else {
                // Determine OS and execute the ping command.
                if( stristr( php_uname( 's' ), 'Windows NT' ) ) {
                        // Windows
                        $cmd = shell_exec( 'ping  ' . escapeshellarg( $target ) );
                }
                else {
                        // *nix
                        $cmd = shell_exec( 'ping  -c 4 ' . escapeshellarg( $target ) );
                }

                // Feedback for the end user
                $html .= "<pre>{$cmd}</pre>";
         }

}

?>
