<?php
/**
 * Optional bounded host activity example. Copyright 2026 David Decker – DECKERWEB.
 * SPDX-License-Identifier: GPL-2.0-or-later
 * Not a forensic audit log: concurrent appends may overwrite each other.
 */
defined( 'ABSPATH' ) || exit;
return array(
 /** @param array $event Component event without input or domain data. @return void Writes only after an explicit host opt-in. */
 'observe' => static function ( array $event ): void {
  if ( ! get_option( 'my_plugin_assistance_activity_enabled', false ) ) { return; }
  $name = $event['ability'] ?? ''; $phase = $event['phase'] ?? ''; $state = $event['state'] ?? '';
  if ( ! is_string( $name ) || ! preg_match( '~^my-plugin/[a-z0-9-]{1,120}$~D', $name ) || ! in_array( $phase, array( 'read', 'preview', 'write', 'confirm', 'apply', 'recover' ), true ) || ! is_string( $state ) || ! preg_match( '/^[a-z_]{1,40}$/D', $state ) ) { return; }
  $rows = array_slice( (array) get_option( 'my_plugin_assistance_activity', array() ), -200 );
  $rows = array_values( array_filter( $rows, static fn( $r ) => is_array( $r ) && ( $r['time'] ?? 0 ) > time() - 90 * DAY_IN_SECONDS ) );
  $rows[] = array( 'time' => time(), 'ability' => $name, 'phase' => $phase, 'state' => $state );
  update_option( 'my_plugin_assistance_activity', array_slice( $rows, -200 ), false );
 },
 /** @return array Recent entries, bounded to 200; does not write. */
 'read' => static function (): array {
  if ( ! current_user_can( 'manage_options' ) ) { return array(); }
  return array_values( array_filter( array_slice( (array) get_option( 'my_plugin_assistance_activity', array() ), -200 ), static fn( $r ) => is_array( $r ) && ( $r['time'] ?? 0 ) > time() - 90 * DAY_IN_SECONDS ) );
 },
 /** @return bool Explicit authorized removal of this host's activity data only. */
 'clear' => static function (): bool { return current_user_can( 'manage_options' ) && delete_option( 'my_plugin_assistance_activity' ); },
);
