<?php
/**
 * Read-only local registration check: wp --user=<id> eval-file check-host.php <host-id>.
 *
 * Copyright 2026 David Decker – DECKERWEB.
 * SPDX-License-Identifier: GPL-2.0-or-later
 */
defined( 'ABSPATH' ) || exit;
if ( ! defined( 'WP_CLI' ) || ! WP_CLI || ! isset( $args[0] ) || ! is_string( $args[0] ) || ! preg_match( '/^[a-z0-9-]{1,80}$/D', $args[0] ) ) {
	throw new RuntimeException( 'Run through WP-CLI eval-file with one fixed host ID.' );
}
$runtime = function_exists( 'deckerweb_abilities_runtime_v1' ) ? deckerweb_abilities_runtime_v1() : null;
if ( ! $runtime ) { WP_CLI::error( 'No compatible component runtime is active.' ); }
$status = $runtime->integration_status( $args[0] );
if ( is_wp_error( $status ) ) { WP_CLI::error( 'Host diagnostics denied or host unavailable. Use an authorized account and an explicit host diagnostics callback.' ); }
if ( empty( $status['functions'] ) ) { WP_CLI::error( 'No functions were registered for this host.' ); }
$problems = array();
foreach ( $status['functions'] ?? array() as $ability ) {
	foreach ( $ability['effective_exposure'] as $name => $exposure ) {
		if ( ! $exposure['registered'] ) { $problems[] = $name; }
	}
}
WP_CLI::line( wp_json_encode( array( 'host' => $args[0], 'status' => $status, 'registration_conflicts' => $problems, 'scope' => 'Local registration, exposure and coarse grants only; no domain callbacks or write/confirmation actions executed.' ), JSON_PRETTY_PRINT | JSON_UNESCAPED_SLASHES ) );
if ( $problems ) { WP_CLI::error( 'Some expected routes are not owned by this runtime.' ); }
