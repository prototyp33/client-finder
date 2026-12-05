export type Json =
  | string
  | number
  | boolean
  | null
  | { [key: string]: Json | undefined }
  | Json[]

export type Database = {
  // Allows to automatically instantiate createClient with right options
  // instead of createClient<Database, { PostgrestVersion: 'XX' }>(URL, KEY)
  __InternalSupabase: {
    PostgrestVersion: "17.1"
  }
  public: {
    Tables: {
      branch_members: {
        Row: {
          branch_id: string
          created_at: string
          role: string
          user_id: string
        }
        ComputedFields: never
        Insert: {
          branch_id: string
          created_at?: string
          role?: string
          user_id: string
        }
        Update: {
          branch_id?: string
          created_at?: string
          role?: string
          user_id?: string
        }
        Relationships: [
          {
            foreignKeyName: "branch_members_branch_id_fkey"
            columns: ["branch_id"]
            isOneToOne: false
            referencedRelation: "branches"
            referencedColumns: ["id"]
          },
        ]
      }
      branches: {
        Row: {
          display_name: string
          id: string
          municipality: string
          target_postal_prefixes: string[]
        }
        ComputedFields: never
        Insert: {
          display_name: string
          id: string
          municipality: string
          target_postal_prefixes?: string[]
        }
        Update: {
          display_name?: string
          id?: string
          municipality?: string
          target_postal_prefixes?: string[]
        }
        Relationships: []
      }
      entities: {
        Row: {
          admin_maturity: NonNullable<Json>
          branch_id: string
          cif: string | null
          cif_verification_status: string | null
          commercial_angles: NonNullable<Json>
          contact_email: string | null
          contact_phone: string | null
          created_at: string
          data_origin: Database["public"]["Enums"]["data_origin"]
          digital_maturity: string | null
          entity_type: Database["public"]["Enums"]["entity_type"]
          estimated_size: string | null
          field_sources: NonNullable<Json>
          founded_year: number | null
          id: string
          location_label: string | null
          metadata: NonNullable<Json>
          name: string
          network_role: Database["public"]["Enums"]["network_role"]
          normalized_name: string
          postal_code: string | null
          service_fit: string | null
          updated_at: string
          vertical_key: string | null
          website: string | null
        }
        ComputedFields: never
        Insert: {
          admin_maturity?: NonNullable<Json>
          branch_id: string
          cif?: string | null
          cif_verification_status?: string | null
          commercial_angles?: NonNullable<Json>
          contact_email?: string | null
          contact_phone?: string | null
          created_at?: string
          data_origin: Database["public"]["Enums"]["data_origin"]
          digital_maturity?: string | null
          entity_type: Database["public"]["Enums"]["entity_type"]
          estimated_size?: string | null
          field_sources?: NonNullable<Json>
          founded_year?: number | null
          id?: string
          location_label?: string | null
          metadata?: NonNullable<Json>
          name: string
          network_role?: Database["public"]["Enums"]["network_role"]
          normalized_name: string
          postal_code?: string | null
          service_fit?: string | null
          updated_at?: string
          vertical_key?: string | null
          website?: string | null
        }
        Update: {
          admin_maturity?: NonNullable<Json>
          branch_id?: string
          cif?: string | null
          cif_verification_status?: string | null
          commercial_angles?: NonNullable<Json>
          contact_email?: string | null
          contact_phone?: string | null
          created_at?: string
          data_origin?: Database["public"]["Enums"]["data_origin"]
          digital_maturity?: string | null
          entity_type?: Database["public"]["Enums"]["entity_type"]
          estimated_size?: string | null
          field_sources?: NonNullable<Json>
          founded_year?: number | null
          id?: string
          location_label?: string | null
          metadata?: NonNullable<Json>
          name?: string
          network_role?: Database["public"]["Enums"]["network_role"]
          normalized_name?: string
          postal_code?: string | null
          service_fit?: string | null
          updated_at?: string
          vertical_key?: string | null
          website?: string | null
        }
        Relationships: [
          {
            foreignKeyName: "entities_branch_id_fkey"
            columns: ["branch_id"]
            isOneToOne: false
            referencedRelation: "branches"
            referencedColumns: ["id"]
          },
          {
            foreignKeyName: "entities_vertical_key_fkey"
            columns: ["vertical_key"]
            isOneToOne: false
            referencedRelation: "vertical_priors"
            referencedColumns: ["vertical_key"]
          },
        ]
      }
      inbound_diagnostics: {
        Row: {
          answers: NonNullable<Json>
          branch_id: string
          cif: string | null
          company_name: string
          contact_email: string
          contact_name: string
          contact_phone: string | null
          converted_lead_id: string | null
          created_at: string
          estimated_hours_lost_month: number | null
          id: string
          lssi_consent_at: string
          red_flags_detected: string[]
          verifactu_risk_level: string | null
        }
        ComputedFields: never
        Insert: {
          answers: NonNullable<Json>
          branch_id: string
          cif?: string | null
          company_name: string
          contact_email: string
          contact_name: string
          contact_phone?: string | null
          converted_lead_id?: string | null
          created_at?: string
          estimated_hours_lost_month?: number | null
          id?: string
          lssi_consent_at?: string
          red_flags_detected?: string[]
          verifactu_risk_level?: string | null
        }
        Update: {
          answers?: NonNullable<Json>
          branch_id?: string
          cif?: string | null
          company_name?: string
          contact_email?: string
          contact_name?: string
          contact_phone?: string | null
          converted_lead_id?: string | null
          created_at?: string
          estimated_hours_lost_month?: number | null
          id?: string
          lssi_consent_at?: string
          red_flags_detected?: string[]
          verifactu_risk_level?: string | null
        }
        Relationships: [
          {
            foreignKeyName: "inbound_diagnostics_branch_id_fkey"
            columns: ["branch_id"]
            isOneToOne: false
            referencedRelation: "branches"
            referencedColumns: ["id"]
          },
          {
            foreignKeyName: "inbound_diagnostics_converted_lead_id_fkey"
            columns: ["converted_lead_id"]
            isOneToOne: false
            referencedRelation: "leads"
            referencedColumns: ["id"]
          },
        ]
      }
      leads: {
        Row: {
          best_graph_degree: number | null
          branch_id: string
          created_at: string
          entity_id: string
          id: string
          is_vetoed: boolean
          lssi_consent_at: string | null
          lssi_consent_source: string | null
          next_followup_at: string | null
          notes: string | null
          priority_score: number | null
          priority_tier: string | null
          score_breakdown: NonNullable<Json>
          score_total: number
          score_version: string
          status: Database["public"]["Enums"]["lead_status"]
          updated_at: string
        }
        ComputedFields: never
        Insert: {
          best_graph_degree?: number | null
          branch_id: string
          created_at?: string
          entity_id: string
          id?: string
          is_vetoed?: boolean
          lssi_consent_at?: string | null
          lssi_consent_source?: string | null
          next_followup_at?: string | null
          notes?: string | null
          priority_score?: number | null
          priority_tier?: string | null
          score_breakdown?: NonNullable<Json>
          score_total?: number
          score_version?: string
          status?: Database["public"]["Enums"]["lead_status"]
          updated_at?: string
        }
        Update: {
          best_graph_degree?: number | null
          branch_id?: string
          created_at?: string
          entity_id?: string
          id?: string
          is_vetoed?: boolean
          lssi_consent_at?: string | null
          lssi_consent_source?: string | null
          next_followup_at?: string | null
          notes?: string | null
          priority_score?: number | null
          priority_tier?: string | null
          score_breakdown?: NonNullable<Json>
          score_total?: number
          score_version?: string
          status?: Database["public"]["Enums"]["lead_status"]
          updated_at?: string
        }
        Relationships: [
          {
            foreignKeyName: "leads_branch_id_fkey"
            columns: ["branch_id"]
            isOneToOne: false
            referencedRelation: "branches"
            referencedColumns: ["id"]
          },
          {
            foreignKeyName: "leads_entity_id_fkey"
            columns: ["entity_id"]
            isOneToOne: true
            referencedRelation: "entities"
            referencedColumns: ["id"]
          },
        ]
      }
      outreach_drafts: {
        Row: {
          approved_at: string | null
          approved_by: string | null
          branch_id: string
          channel: Database["public"]["Enums"]["outreach_channel"]
          created_at: string
          draft_body: string
          id: string
          lead_id: string
          sent_at: string | null
          status: Database["public"]["Enums"]["draft_status"]
          subject: string | null
          target_kind: string
        }
        ComputedFields: never
        Insert: {
          approved_at?: string | null
          approved_by?: string | null
          branch_id: string
          channel: Database["public"]["Enums"]["outreach_channel"]
          created_at?: string
          draft_body: string
          id?: string
          lead_id: string
          sent_at?: string | null
          status?: Database["public"]["Enums"]["draft_status"]
          subject?: string | null
          target_kind: string
        }
        Update: {
          approved_at?: string | null
          approved_by?: string | null
          branch_id?: string
          channel?: Database["public"]["Enums"]["outreach_channel"]
          created_at?: string
          draft_body?: string
          id?: string
          lead_id?: string
          sent_at?: string | null
          status?: Database["public"]["Enums"]["draft_status"]
          subject?: string | null
          target_kind?: string
        }
        Relationships: [
          {
            foreignKeyName: "outreach_drafts_branch_id_fkey"
            columns: ["branch_id"]
            isOneToOne: false
            referencedRelation: "branches"
            referencedColumns: ["id"]
          },
          {
            foreignKeyName: "outreach_drafts_lead_id_fkey"
            columns: ["lead_id"]
            isOneToOne: false
            referencedRelation: "leads"
            referencedColumns: ["id"]
          },
        ]
      }
      relationships: {
        Row: {
          branch_id: string
          confidence_score: number
          created_at: string
          id: string
          layer: number
          notes: string | null
          public_source: string
          relationship_type: string
          source_entity_id: string
          target_entity_id: string
          verified_by_human: boolean
        }
        ComputedFields: never
        Insert: {
          branch_id: string
          confidence_score?: number
          created_at?: string
          id?: string
          layer: number
          notes?: string | null
          public_source: string
          relationship_type: string
          source_entity_id: string
          target_entity_id: string
          verified_by_human?: boolean
        }
        Update: {
          branch_id?: string
          confidence_score?: number
          created_at?: string
          id?: string
          layer?: number
          notes?: string | null
          public_source?: string
          relationship_type?: string
          source_entity_id?: string
          target_entity_id?: string
          verified_by_human?: boolean
        }
        Relationships: [
          {
            foreignKeyName: "relationships_branch_id_fkey"
            columns: ["branch_id"]
            isOneToOne: false
            referencedRelation: "branches"
            referencedColumns: ["id"]
          },
          {
            foreignKeyName: "relationships_source_entity_id_fkey"
            columns: ["source_entity_id"]
            isOneToOne: false
            referencedRelation: "entities"
            referencedColumns: ["id"]
          },
          {
            foreignKeyName: "relationships_target_entity_id_fkey"
            columns: ["target_entity_id"]
            isOneToOne: false
            referencedRelation: "entities"
            referencedColumns: ["id"]
          },
        ]
      }
      scoring_weights: {
        Row: {
          decay_lambda: number
          feature_key: string
          is_active: boolean
          max_weight: number
          rationale: string | null
          version: string
        }
        ComputedFields: never
        Insert: {
          decay_lambda?: number
          feature_key: string
          is_active?: boolean
          max_weight: number
          rationale?: string | null
          version: string
        }
        Update: {
          decay_lambda?: number
          feature_key?: string
          is_active?: boolean
          max_weight?: number
          rationale?: string | null
          version?: string
        }
        Relationships: []
      }
      signals: {
        Row: {
          branch_id: string
          dedupe_key: string | null
          detected_at: string
          entity_id: string
          id: string
          is_active: boolean
          raw_payload: NonNullable<Json>
          signal_type: Database["public"]["Enums"]["signal_type"]
          source_url: string | null
          summary: string
        }
        ComputedFields: never
        Insert: {
          branch_id: string
          dedupe_key?: string | null
          detected_at?: string
          entity_id: string
          id?: string
          is_active?: boolean
          raw_payload?: NonNullable<Json>
          signal_type: Database["public"]["Enums"]["signal_type"]
          source_url?: string | null
          summary: string
        }
        Update: {
          branch_id?: string
          dedupe_key?: string | null
          detected_at?: string
          entity_id?: string
          id?: string
          is_active?: boolean
          raw_payload?: NonNullable<Json>
          signal_type?: Database["public"]["Enums"]["signal_type"]
          source_url?: string | null
          summary?: string
        }
        Relationships: [
          {
            foreignKeyName: "signals_branch_id_fkey"
            columns: ["branch_id"]
            isOneToOne: false
            referencedRelation: "branches"
            referencedColumns: ["id"]
          },
          {
            foreignKeyName: "signals_entity_id_fkey"
            columns: ["entity_id"]
            isOneToOne: false
            referencedRelation: "entities"
            referencedColumns: ["id"]
          },
        ]
      }
      vertical_priors: {
        Row: {
          base_points: number
          bayesian_retention: number
          historical_n: number
          is_vetoed: boolean
          vertical_key: string
          woe: number
        }
        ComputedFields: never
        Insert: {
          base_points: number
          bayesian_retention: number
          historical_n: number
          is_vetoed?: boolean
          vertical_key: string
          woe: number
        }
        Update: {
          base_points?: number
          bayesian_retention?: number
          historical_n?: number
          is_vetoed?: boolean
          vertical_key?: string
          woe?: number
        }
        Relationships: []
      }
    }
    Views: {
      [_ in never]: never
    }
    Functions: {
      find_warm_paths: {
        Args: {
          p_branch_id: string
          p_include_cross_branch?: boolean
          p_max_hops?: number
          p_target_entity_id: string
        }
        Returns: {
          degree: number
          min_confidence: number
          path_entity_ids: string[]
          path_names: string[]
          path_relations: string[]
        }[]
      }
      user_has_branch_access: {
        Args: { target_branch: string }
        Returns: boolean
      }
    }
    Enums: {
      data_origin:
        | "borme_public"
        | "bdns_public"
        | "placsp_contractes"
        | "google_places"
        | "job_board_public"
        | "association_directory"
        | "inbound_diagnostic"
        | "manual_voluntary"
      draft_status: "pending_review" | "approved" | "sent" | "rejected"
      entity_type: "company" | "person" | "association"
      lead_status:
        | "detectado"
        | "enriquecido"
        | "ruta_identificada"
        | "contactado"
        | "diagnostico"
        | "propuesta"
        | "cliente"
        | "descartado"
      network_role:
        | "internal_team"
        | "promoter_client"
        | "active_client"
        | "prospect"
        | "decisor"
        | "association_hub"
      outreach_channel:
        | "warm_intro_request"
        | "phone_call"
        | "linkedin"
        | "postal_mail"
        | "in_person_visit"
        | "email_with_consent"
      signal_type:
        | "borme_incumplimiento_cuentas"
        | "empleo_administrativo"
        | "borme_cambio_admin"
        | "borme_ampliacion_capital"
        | "borme_constitucion"
        | "bdns_subvencion"
        | "contrato_publico"
        | "expansion_digital"
        | "inbound_verifactu"
        | "compliance_web_roto"
        | "cambio_denominacion_control"
        | "relevo_grupo_familiar"
        | "regimen_intermediacion"
        | "contratacion_cataluna"
        | "aval_ico_garantia"
        | "subvencion_minimis"
    }
    CompositeTypes: {
      [_ in never]: never
    }
  }
}

type DatabaseWithoutInternals = Omit<Database, "__InternalSupabase">

type DefaultSchema = DatabaseWithoutInternals[Extract<keyof Database, "public">]

export type Tables<
  DefaultSchemaTableNameOrOptions extends
    | keyof (DefaultSchema["Tables"] & DefaultSchema["Views"])
    | { schema: keyof DatabaseWithoutInternals },
  TableName extends (DefaultSchemaTableNameOrOptions extends {
    schema: keyof DatabaseWithoutInternals
  }
    ? keyof (DatabaseWithoutInternals[DefaultSchemaTableNameOrOptions["schema"]]["Tables"] &
        DatabaseWithoutInternals[DefaultSchemaTableNameOrOptions["schema"]]["Views"])
    : never) = never,
> = DefaultSchemaTableNameOrOptions extends {
  schema: keyof DatabaseWithoutInternals
}
  ? (DatabaseWithoutInternals[DefaultSchemaTableNameOrOptions["schema"]]["Tables"] &
      DatabaseWithoutInternals[DefaultSchemaTableNameOrOptions["schema"]]["Views"])[TableName] extends {
      Row: infer R
    }
    ? R
    : never
  : DefaultSchemaTableNameOrOptions extends keyof (DefaultSchema["Tables"] &
        DefaultSchema["Views"])
    ? (DefaultSchema["Tables"] &
        DefaultSchema["Views"])[DefaultSchemaTableNameOrOptions] extends {
        Row: infer R
      }
      ? R
      : never
    : never

export type TablesInsert<
  DefaultSchemaTableNameOrOptions extends
    | keyof DefaultSchema["Tables"]
    | { schema: keyof DatabaseWithoutInternals },
  TableName extends (DefaultSchemaTableNameOrOptions extends {
    schema: keyof DatabaseWithoutInternals
  }
    ? keyof DatabaseWithoutInternals[DefaultSchemaTableNameOrOptions["schema"]]["Tables"]
    : never) = never,
> = DefaultSchemaTableNameOrOptions extends {
  schema: keyof DatabaseWithoutInternals
}
  ? DatabaseWithoutInternals[DefaultSchemaTableNameOrOptions["schema"]]["Tables"][TableName] extends {
      Insert: infer I
    }
    ? I
    : never
  : DefaultSchemaTableNameOrOptions extends keyof DefaultSchema["Tables"]
    ? DefaultSchema["Tables"][DefaultSchemaTableNameOrOptions] extends {
        Insert: infer I
      }
      ? I
      : never
    : never

export type TablesUpdate<
  DefaultSchemaTableNameOrOptions extends
    | keyof DefaultSchema["Tables"]
    | { schema: keyof DatabaseWithoutInternals },
  TableName extends (DefaultSchemaTableNameOrOptions extends {
    schema: keyof DatabaseWithoutInternals
  }
    ? keyof DatabaseWithoutInternals[DefaultSchemaTableNameOrOptions["schema"]]["Tables"]
    : never) = never,
> = DefaultSchemaTableNameOrOptions extends {
  schema: keyof DatabaseWithoutInternals
}
  ? DatabaseWithoutInternals[DefaultSchemaTableNameOrOptions["schema"]]["Tables"][TableName] extends {
      Update: infer U
    }
    ? U
    : never
  : DefaultSchemaTableNameOrOptions extends keyof DefaultSchema["Tables"]
    ? DefaultSchema["Tables"][DefaultSchemaTableNameOrOptions] extends {
        Update: infer U
      }
      ? U
      : never
    : never

export type Enums<
  DefaultSchemaEnumNameOrOptions extends
    | keyof DefaultSchema["Enums"]
    | { schema: keyof DatabaseWithoutInternals },
  EnumName extends (DefaultSchemaEnumNameOrOptions extends {
    schema: keyof DatabaseWithoutInternals
  }
    ? keyof DatabaseWithoutInternals[DefaultSchemaEnumNameOrOptions["schema"]]["Enums"]
    : never) = never,
> = DefaultSchemaEnumNameOrOptions extends {
  schema: keyof DatabaseWithoutInternals
}
  ? DatabaseWithoutInternals[DefaultSchemaEnumNameOrOptions["schema"]]["Enums"][EnumName]
  : DefaultSchemaEnumNameOrOptions extends keyof DefaultSchema["Enums"]
    ? DefaultSchema["Enums"][DefaultSchemaEnumNameOrOptions]
    : never

export type CompositeTypes<
  PublicCompositeTypeNameOrOptions extends
    | keyof DefaultSchema["CompositeTypes"]
    | { schema: keyof DatabaseWithoutInternals },
  CompositeTypeName extends (PublicCompositeTypeNameOrOptions extends {
    schema: keyof DatabaseWithoutInternals
  }
    ? keyof DatabaseWithoutInternals[PublicCompositeTypeNameOrOptions["schema"]]["CompositeTypes"]
    : never) = never,
> = PublicCompositeTypeNameOrOptions extends {
  schema: keyof DatabaseWithoutInternals
}
  ? DatabaseWithoutInternals[PublicCompositeTypeNameOrOptions["schema"]]["CompositeTypes"][CompositeTypeName]
  : PublicCompositeTypeNameOrOptions extends keyof DefaultSchema["CompositeTypes"]
    ? DefaultSchema["CompositeTypes"][PublicCompositeTypeNameOrOptions]
    : never

export const Constants = {
  public: {
    Enums: {
      data_origin: [
        "borme_public",
        "bdns_public",
        "placsp_contractes",
        "google_places",
        "job_board_public",
        "association_directory",
        "inbound_diagnostic",
        "manual_voluntary",
      ],
      draft_status: ["pending_review", "approved", "sent", "rejected"],
      entity_type: ["company", "person", "association"],
      lead_status: [
        "detectado",
        "enriquecido",
        "ruta_identificada",
        "contactado",
        "diagnostico",
        "propuesta",
        "cliente",
        "descartado",
      ],
      network_role: [
        "internal_team",
        "promoter_client",
        "active_client",
        "prospect",
        "decisor",
        "association_hub",
      ],
      outreach_channel: [
        "warm_intro_request",
        "phone_call",
        "linkedin",
        "postal_mail",
        "in_person_visit",
        "email_with_consent",
      ],
      signal_type: [
        "borme_incumplimiento_cuentas",
        "empleo_administrativo",
        "borme_cambio_admin",
        "borme_ampliacion_capital",
        "borme_constitucion",
        "bdns_subvencion",
        "contrato_publico",
        "expansion_digital",
        "inbound_verifactu",
        "compliance_web_roto",
        "cambio_denominacion_control",
        "relevo_grupo_familiar",
        "regimen_intermediacion",
        "contratacion_cataluna",
        "aval_ico_garantia",
        "subvencion_minimis",
      ],
    },
  },
} as const
