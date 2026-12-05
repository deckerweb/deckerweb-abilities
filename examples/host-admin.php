<?php
/**
 * Optional host-owned settings example. Copyright 2026 David Decker – DECKERWEB.
 * SPDX-License-Identifier: GPL-2.0-or-later
 * Include once from the sample host main file; not part of the runtime archive.
 * Merge texts into the host's EN/DE (Du/Sie) catalogs before distribution.
 */
defined( 'ABSPATH' ) || exit;

/** @return void Adds only the sample host settings page for administrators. */
add_action( 'admin_menu', static function (): void {
 add_options_page( __( 'AI and assistant access', 'my-plugin' ), __( 'AI and assistant access', 'my-plugin' ), 'manage_options', 'my-plugin-assistance', 'my_plugin_assistance_screen' );
} );

/**
 * Save an explicit allowlist of sample capabilities; never grant new functions through defaults.
 * @return void Checks the native session, capability and nonce; redirects after saving.
 */
function my_plugin_assistance_save(): void {
 if ( ! current_user_can( 'manage_options' ) ) { wp_die( esc_html__( 'Access denied.', 'my-plugin' ), '', array( 'response' => 403 ) ); }
 check_admin_referer( 'my_plugin_assistance' );
 $posted = isset( $_POST['grants'] ) && is_array( $_POST['grants'] ) ? wp_unslash( $_POST['grants'] ) : array();
 $allowed = array( 'my-plugin/read-sample' => array( 'read' ), 'my-plugin/change-sample' => array( 'write', 'confirm', 'apply', 'recover' ) );
 $grants = array();
 foreach ( $allowed as $name => $phases ) {
  foreach ( $phases as $phase ) { $grants[$name][$phase] = isset( $posted[$name] ) && is_array( $posted[$name] ) && isset( $posted[$name][$phase] ) && 'yes' === $posted[$name][$phase]; }
 }
 update_option( 'my_plugin_assistance_grants', $grants, false );
 update_option( 'my_plugin_assistance_activity_enabled', isset( $_POST['activity'] ) && 'yes' === $_POST['activity'], false );
 wp_safe_redirect( add_query_arg( 'settings-updated', 'true', admin_url( 'options-general.php?page=my-plugin-assistance' ) ) ); exit;
}
add_action( 'admin_post_my_plugin_assistance_save', 'my_plugin_assistance_save' );

/**
 * Render native host settings with local status, explicit grants and safe setup links.
 * @return void Escaped HTML; no plugin installation, credentials or external connection is performed.
 */
function my_plugin_assistance_screen(): void {
 if ( ! current_user_can( 'manage_options' ) ) { return; }
 $runtime = function_exists( 'deckerweb_abilities_runtime_v1' ) ? deckerweb_abilities_runtime_v1() : null;
 $status = $runtime ? $runtime->integration_status( 'my-plugin' ) : null;
 echo '<div class="wrap"><h1>' . esc_html__( 'AI and assistant access', 'my-plugin' ) . '</h1>';
 if ( ! is_array( $status ) ) { echo '<p>' . esc_html__( 'Assistant functions are currently unavailable. Existing settings are retained.', 'my-plugin' ) . '</p></div>'; return; }
 if ( isset( $_GET['settings-updated'] ) ) { echo '<div class="notice notice-success"><p>' . esc_html__( 'Access settings saved.', 'my-plugin' ) . '</p></div>'; }
 echo '<p>' . esc_html__( 'Grant only the functions you want assistants to use. Changes also require your personal confirmation of the exact proposal.', 'my-plugin' ) . '</p>';
 echo '<h2>' . esc_html__( 'Connections', 'my-plugin' ) . '</h2><ul>';
 foreach ( array( 'mcp_adapter' => 'MCP Adapter', 'wpvibe' => 'WPVibe' ) as $key => $label ) {
  echo '<li><strong>' . esc_html( $label ) . '</strong>: ' . esc_html( $status[$key]['loaded'] ? __( 'Plugin loaded locally', 'my-plugin' ) : __( 'Plugin not loaded', 'my-plugin' ) ) . '</li>';
 }
 echo '</ul><p>' . esc_html__( 'Local availability does not verify an external account or cloud connection.', 'my-plugin' ) . '</p>';
 if ( $status['mcp_adapter']['loaded'] ) { echo '<p>' . esc_html__( 'MCP endpoint', 'my-plugin' ) . ': <code>' . esc_html( $status['mcp_adapter']['endpoint'] ) . '</code></p>'; }
 foreach ( array( 'mcp-adapter' => 'MCP Adapter', 'vibe-ai' => 'WPVibe' ) as $slug => $label ) {
  if ( current_user_can( 'install_plugins' ) ) { echo '<p><a href="' . esc_url( self_admin_url( 'plugin-install.php?tab=plugin-information&plugin=' . $slug ) ) . '">' . esc_html( $label ) . '</a></p>'; }
 }
 echo '<p><a href="' . esc_url( admin_url( 'profile.php#application-passwords-section' ) ) . '">' . esc_html__( 'Manage application passwords in your profile', 'my-plugin' ) . '</a></p>';
 echo '<h2>' . esc_html__( 'Allowed functions', 'my-plugin' ) . '</h2><form method="post" action="' . esc_url( admin_url( 'admin-post.php' ) ) . '"><input type="hidden" name="action" value="my_plugin_assistance_save">';
 wp_nonce_field( 'my_plugin_assistance' );
 $labels = array( 'read' => __( 'Read', 'my-plugin' ), 'write' => __( 'Create proposals', 'my-plugin' ), 'confirm' => __( 'Personally confirm proposals', 'my-plugin' ), 'apply' => __( 'Apply confirmed proposals', 'my-plugin' ), 'recover' => __( 'Check previous results', 'my-plugin' ) );
 $examples = array( 'my-plugin/read-sample' => __( 'Example: Show the current sample setting.', 'my-plugin' ), 'my-plugin/change-sample' => __( 'Example: Propose changing the sample setting and show its effects.', 'my-plugin' ) );
 foreach ( $status['functions'] as $function ) {
  echo '<fieldset><legend><strong>' . esc_html( $function['label'] ) . '</strong></legend><p>' . esc_html( $function['description'] ) . '</p><p>' . esc_html( $examples[$function['name']] ?? '' ) . '</p>';
  foreach ( $function['grants'] as $phase => $on ) { echo '<p><label><input type="checkbox" name="grants[' . esc_attr( $function['name'] ) . '][' . esc_attr( $phase ) . ']" value="yes" ' . checked( $on, true, false ) . '> ' . esc_html( $labels[$phase] ?? $phase ) . '</label></p>'; }
  echo '</fieldset>';
 }
 echo '<p><label><input type="checkbox" name="activity" value="yes" ' . checked( (bool) get_option( 'my_plugin_assistance_activity_enabled', false ), true, false ) . '> ' . esc_html__( 'Keep a limited activity overview', 'my-plugin' ) . '</label></p><p>' . esc_html__( 'Optional: keep at most 200 events for display for up to 90 days. No inputs or content. This is not a complete audit log; expired stored rows are removed on the next recorded event or by explicit host maintenance.', 'my-plugin' ) . '</p>';
 submit_button( __( 'Save access settings', 'my-plugin' ) );
 echo '</form>';
 $activity = require __DIR__ . '/host-activity.php';
 echo '<h2>' . esc_html__( 'Recent activity', 'my-plugin' ) . '</h2><ul>';
 foreach ( $activity['read']() as $event ) { echo '<li>' . esc_html( wp_date( 'Y-m-d H:i', $event['time'] ) . ' · ' . $event['ability'] . ' · ' . $event['phase'] . ' · ' . $event['state'] ) . '</li>'; }
 echo '</ul></div>';
}
