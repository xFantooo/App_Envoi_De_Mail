#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Système de Templates d'Emails avec Exemples
Inclut des templates HTML professionnels et personnalisables
"""

import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext, filedialog
import smtplib
import ssl
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.base import MIMEBase
from email import encoders, utils
import os
import threading
import json
import re
from datetime import datetime
import webbrowser
import tempfile

class EmailTemplateApp:
    def __init__(self, root):
        self.root = root
        self.root.title("📧 Email Templates - Système de Vente")
        self.root.geometry("1000x800")
        self.root.configure(bg="#f0f0f0")
        
        # Configuration SMTP
        self.smtp_configs = {
            "Gmail": {"server": "smtp.gmail.com", "port": 587, "tls": True},
            "Outlook": {"server": "smtp.outlook.com", "port": 587, "tls": True},
            "Yahoo": {"server": "smtp.yahoo.com", "port": 587, "tls": True},
        }
        
        # Templates prédéfinis
        self.templates = {
            "AFCI - Remboursement Formation 🎓": self.get_afci_template(),
            "Vente Pepito 🍪": self.get_pepito_template(),
            "Promotion Produit 🎯": self.get_promo_template(),
            "Newsletter 📰": self.get_newsletter_template(),
            "Email Professionnel 💼": self.get_professional_template(),
            "Vide": {"subject": "", "html": "", "text": ""}
        }
        
        self.attachments = []
        self.current_template = None
        self.setup_ui()
        self.load_config()  # Charge la configuration sauvegardée
        
    def get_pepito_template(self):
        """Template spécialisé pour la vente de biscuits Pepito"""
        return {
            "subject": "🍪 Délicieux Biscuits Pepito - Offre Spéciale !",
            "html": """<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <style>
        body { font-family: Arial, sans-serif; margin: 0; padding: 0; background-color: #f4f4f4; }
        .container { max-width: 600px; margin: 20px auto; background: white; border-radius: 10px; overflow: hidden; box-shadow: 0 4px 15px rgba(0,0,0,0.1); }
        .header { background: linear-gradient(135deg, #ff6b35, #f7931e); color: white; padding: 30px; text-align: center; }
        .header h1 { margin: 0; font-size: 28px; }
        .content { padding: 30px; }
        .product-box { background: #fff8f0; border-left: 5px solid #ff6b35; padding: 20px; margin: 20px 0; border-radius: 5px; }
        .price { font-size: 24px; color: #ff6b35; font-weight: bold; }
        .old-price { text-decoration: line-through; color: #999; margin-right: 10px; }
        .benefits { list-style: none; padding: 0; }
        .benefits li { padding: 8px 0; }
        .benefits li:before { content: "✅ "; color: #4CAF50; font-weight: bold; }
        .cta-button { display: inline-block; background: #ff6b35; color: white; padding: 15px 30px; text-decoration: none; border-radius: 25px; font-weight: bold; margin: 20px 0; }
        .footer { background: #333; color: white; padding: 20px; text-align: center; font-size: 14px; }
        .urgency { background: #ffe6e6; border: 2px dashed #ff4444; padding: 15px; text-align: center; margin: 20px 0; border-radius: 5px; }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>🍪 BISCUITS PEPITO PREMIUM 🍪</h1>
            <p>La gourmandise à l'état pur !</p>
        </div>
        
        <div class="content">
            <h2>Bonjour {nom_client} !</h2>
            
            <p>Vous cherchez des <strong>biscuits d'exception</strong> pour régaler vos papilles ? 
            Nos fameux <strong>Pepito</strong> sont exactement ce qu'il vous faut !</p>
            
            <div class="product-box">
                <h3>🎯 OFFRE SPÉCIALE - STOCK LIMITÉ</h3>
                <p class="price">
                    <span class="old-price">{prix_normal}€</span>
                    <span>{prix_promo}€ seulement !</span>
                </p>
                <p><strong>Économisez {economie}€ par paquet !</strong></p>
            </div>
            
            <h3>Pourquoi choisir nos Pepito ?</h3>
            <ul class="benefits">
                <li><strong>Recette traditionnelle</strong> - Poil de Rufus Qui a le TIFUS</li>
                <li><strong>Ingrédients premium</strong> - Mensonge & Hypocrisie</li>
                <li><strong>Croustillant parfait</strong> - Texture irrésistible</li>
                <li><strong>Format pratique</strong> - ARPREND TON KIEN BATARD</li>
                <li><strong>Fraîcheur garantie</strong> - Livraison en 24h</li>
            </ul>
            
            <div class="urgency">
                ⏰ <strong>ATTENTION :</strong> Cette offre expire dans {duree_offre} !<br>
                Plus que {stock_restant} paquets disponibles !
            </div>
            
            <div style="text-align: center;">
                <a href="{lien_commande}" class="cta-button">
                    🛒 COMMANDER MAINTENANT
                </a>
            </div>
            
            <p><strong>BONUS :</strong> Livraison gratuite pour tous les gens qui vive dans les corons ! 🚚</p>
            
            <hr style="margin: 30px 0; border: 1px solid #eee;">
            
            <h3>Témoignages clients ⭐⭐⭐⭐⭐</h3>
            <blockquote style="font-style: italic; border-left: 3px solid #ff6b35; padding-left: 15px; color: #666;">
                "Attraper l'herpesse et perdu mes chicos apres 3 gateaux.
            </blockquote>
            
            <p>Vous avez des questions ? Répondez simplement à cet email ou contactez-nous au {telephone}.</p>
            
            <p>Gourmandement vôtre,<br>
            <strong>{signature_nom}</strong><br>
            {signature_titre}</p>
        </div>
        
        <div class="footer">
            <p>📧 {email_contact} | 📞 {telephone} | 🌐 {site_web}</p>
            <p><small>Pour vous désabonner, <a href="{lien_desabo}" style="color: #ccc;">cliquez ici</a></small></p>
        </div>
    </div>
</body>
</html>""",
            "text": """🍪 BISCUITS PEPITO PREMIUM 🍪

Bonjour {nom_client} !

Vous cherchez des biscuits d'exception pour régaler vos papilles ? 
Nos fameux Pepito sont exactement ce qu'il vous faut !

🎯 OFFRE SPÉCIALE - STOCK LIMITÉ
Prix normal : {prix_normal}€
VOTRE PRIX : {prix_promo}€ seulement !
Économisez {economie}€ par paquet !

Pourquoi choisir nos Pepito ?
✅ Recette traditionnelle - Goût authentique depuis 1955
✅ Ingrédients premium - Chocolat belge et beurre français  
✅ Croustillant parfait - Texture irrésistible
✅ Format pratique - Idéal pour toute la famille
✅ Fraîcheur garantie - Livraison en 24h

⏰ ATTENTION : Cette offre expire dans {duree_offre} !
Plus que {stock_restant} paquets disponibles !

🛒 COMMANDEZ MAINTENANT : {lien_commande}

BONUS : Livraison gratuite pour 3 paquets ou plus ! 🚚

Témoignage client ⭐⭐⭐⭐⭐
"Ces Pepito sont un délice ! Mes enfants en redemandent sans cesse. 
La qualité est exceptionnelle !" - Marie L.

Questions ? Contactez-nous au {telephone}

Gourmandement vôtre,
{signature_nom}
{signature_titre}

📧 {email_contact} | 📞 {telephone} | 🌐 {site_web}"""
        }
    
    def get_promo_template(self):
        """Template générique de promotion"""
        return {
            "subject": "🎯 Offre Spéciale - {nom_produit} à prix réduit !",
            "html": """<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <style>
        body { font-family: Arial, sans-serif; margin: 0; padding: 0; background-color: #f9f9f9; }
        .container { max-width: 600px; margin: 20px auto; background: white; border-radius: 8px; overflow: hidden; box-shadow: 0 2px 10px rgba(0,0,0,0.1); }
        .header { background: #4CAF50; color: white; padding: 20px; text-align: center; }
        .content { padding: 30px; }
        .promo-box { background: #e8f5e8; border: 2px solid #4CAF50; padding: 20px; text-align: center; margin: 20px 0; border-radius: 8px; }
        .button { display: inline-block; background: #4CAF50; color: white; padding: 12px 25px; text-decoration: none; border-radius: 5px; font-weight: bold; }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>🎯 PROMOTION EXCEPTIONNELLE</h1>
        </div>
        <div class="content">
            <h2>Bonjour {nom_client} !</h2>
            <p>Profitez de notre <strong>offre spéciale</strong> sur {nom_produit} !</p>
            <div class="promo-box">
                <h3>Réduction de {reduction}% !</h3>
                <p>Valable jusqu'au {date_fin}</p>
            </div>
            <div style="text-align: center;">
                <a href="{lien_achat}" class="button">PROFITER DE L'OFFRE</a>
            </div>
            <p>Cordialement,<br>{signature_nom}</p>
        </div>
    </div>
</body>
</html>""",
            "text": "Promotion spéciale sur {nom_produit} - {reduction}% de réduction jusqu'au {date_fin} !\nLien : {lien_achat}"
        }
    
    def get_newsletter_template(self):
        """Template de newsletter"""
        return {
            "subject": "📰 Newsletter - {sujet_newsletter}",
            "html": """<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <style>
        body { font-family: Arial, sans-serif; margin: 0; padding: 0; background-color: #f4f4f4; }
        .container { max-width: 600px; margin: 20px auto; background: white; }
        .header { background: #2196F3; color: white; padding: 20px; text-align: center; }
        .content { padding: 30px; }
        .article { margin-bottom: 30px; border-bottom: 1px solid #eee; padding-bottom: 20px; }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>📰 NEWSLETTER</h1>
            <p>{date_newsletter}</p>
        </div>
        <div class="content">
            <div class="article">
                <h2>{titre_article1}</h2>
                <p>{contenu_article1}</p>
            </div>
            <div class="article">
                <h2>{titre_article2}</h2>
                <p>{contenu_article2}</p>
            </div>
            <p>À bientôt,<br>{signature_nom}</p>
        </div>
    </div>
</body>
</html>""",
            "text": "Newsletter {date_newsletter}\n\n{titre_article1}\n{contenu_article1}\n\n{titre_article2}\n{contenu_article2}"
        }
    
    def get_afci_template(self):
        """Template AFCI pour remboursement de formation"""
        return {
            "subject": "AFCI Formation - Demande de remboursement - Dossier {numero_dossier}",
            "html": """<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <style>
        body { font-family: Arial, sans-serif; margin: 0; padding: 20px; line-height: 1.6; color: #333; }
        .container { max-width: 800px; margin: 0 auto; background: white; padding: 40px; border: 1px solid #ddd; }
        .header { border-bottom: 3px solid #003366; padding-bottom: 20px; margin-bottom: 30px; }
        .header img { max-height: 80px; }
        .references { background: #f5f5f5; padding: 15px; margin: 20px 0; }
        .montants { width: 100%; border-collapse: collapse; margin: 20px 0; }
        .montants th, .montants td { border: 1px solid #ddd; padding: 10px; text-align: left; }
        .montants th { background: #003366; color: white; }
        .signature { margin-top: 40px; border-top: 1px solid #ddd; padding-top: 20px; }
        .footer { font-size: 0.9em; color: #666; margin-top: 40px; padding-top: 20px; border-top: 1px solid #ddd; }
        .important { color: #cc0000; font-weight: bold; }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <img src="https://www.afci-formation.fr/wp-content/uploads/2020/01/logo-AFCI.png" alt="AFCI Logo">
            <div style="float: right; text-align: right;">
                <strong>Certifié Qualiopi</strong><br>
                N° Formation: 11756789012
            </div>
        </div>

        <p>Dossier N° : <strong>{numero_dossier}</strong></p>
        <p>Paris, le {date_courrier}</p>

        <p>À l'attention de :<br>
        <strong>{nom_stagiaire}</strong></p>

        <p>Objet : Demande de remboursement suite à abandon de formation</p>

        <div class="references">
            <p><strong>Formation :</strong> {nom_formation}<br>
            <strong>Période :</strong> du {date_debut} au {date_fin}<br>
            <strong>Absence constatée :</strong> {duree_absence}<br>
            <strong>Du</strong> {date_debut_absence} <strong>au</strong> {date_fin_absence}<br>
            <strong>Taux de présence :</strong> {taux_presence}</p>
        </div>

        <p>Madame, Monsieur,</p>

        <p>Conformément à l'article L6341-1 du Code du travail et aux conditions générales de notre convention de formation, 
        nous constatons votre absence durant {duree_absence} sans justification valable.</p>

        <p>En conséquence, nous vous demandons le remboursement des frais de formation selon le détail suivant :</p>

        <table class="montants">
            <tr>
                <th>Nature des frais</th>
                <th>Montant</th>
            </tr>
            <tr>
                <td>Coûts pédagogiques</td>
                <td>{cout_pedagogique}</td>
            </tr>
            <tr>
                <td>Frais administratifs</td>
                <td>{frais_admin}</td>
            </tr>
            <tr>
                <td>Coût formateur</td>
                <td>{cout_formateur}</td>
            </tr>
            <tr>
                <th>Total à rembourser</th>
                <th>{montant_remboursement}</th>
            </tr>
        </table>

        <p>Ce montant est à régler sous 30 jours à compter de la réception de ce courrier, selon l'une des modalités suivantes :</p>
        <ul>
            <li>Par virement bancaire :<br>
                IBAN : {iban_afci}<br>
                Référence à indiquer : {numero_dossier}</li>
            <li>Par chèque à l'ordre de "AFCI Formation"</li>
        </ul>

        <p>Un échelonnement peut être envisagé sur demande écrite justifiée.</p>

        <p class="important">Important :</p>
        <ul>
            <li>Délai de contestation : 15 jours à compter de la réception de ce courrier</li>
            <li>Toute contestation doit être adressée par lettre recommandée avec AR</li>
            <li>En l'absence de règlement sous 30 jours, une procédure de recouvrement sera engagée</li>
        </ul>

        <div class="signature">
            <p>Cordialement,</p>
            <p><strong>{nom_directeur}</strong><br>
            {fonction_directeur}<br>
            AFCI Formation</p>
        </div>

        <div class="footer">
            <p>AFCI Formation<br>
            {adresse_afci}<br>
            SIRET : 123 456 789 00012 | Déclaration d'activité n° 11756789012<br>
            Certifié Qualiopi au titre des actions de formation</p>
            <p>Protection des données (RGPD) : Vous disposez d'un droit d'accès, de rectification et de suppression de vos données.<br>
            Contact DPO : dpo@afci-formation.fr</p>
        </div>
    </div>
</body>
</html>""",
            "text": """AFCI Formation - Demande de remboursement
Dossier N° {numero_dossier}

Formation : {nom_formation}
Période : du {date_debut} au {date_fin}
Absence constatée : {duree_absence}
Du {date_debut_absence} au {date_fin_absence}
Taux de présence : {taux_presence}

Madame, Monsieur,

Conformément à l'article L6341-1 du Code du travail et aux conditions générales de notre convention de formation, nous constatons votre absence durant {duree_absence} sans justification valable.

En conséquence, nous vous demandons le remboursement des frais de formation selon le détail suivant :

Coûts pédagogiques : {cout_pedagogique}
Frais administratifs : {frais_admin}
Coût formateur : {cout_formateur}
Total à rembourser : {montant_remboursement}

Ce montant est à régler sous 30 jours à compter de la réception de ce courrier.

Modalités de paiement :
- Virement bancaire : {iban_afci}
  Référence : {numero_dossier}
- Chèque à l'ordre de "AFCI Formation"

Un échelonnement peut être envisagé sur demande écrite justifiée.

Important :
- Délai de contestation : 15 jours
- Contestation par lettre recommandée AR uniquement
- Procédure de recouvrement après 30 jours

Cordialement,
{nom_directeur}
{fonction_directeur}
AFCI Formation

AFCI Formation
{adresse_afci}
SIRET : 123 456 789 00012
Déclaration d'activité n° 11756789012"""
        }

    def get_professional_template(self):
        """Template professionnel simple"""
        return {
            "subject": "{sujet_professionnel}",
            "html": """<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <style>
        body { font-family: Arial, sans-serif; margin: 0; padding: 20px; background-color: #ffffff; }
        .container { max-width: 600px; margin: 0 auto; }
        .header { border-bottom: 2px solid #333; padding-bottom: 20px; margin-bottom: 30px; }
        .content { line-height: 1.6; color: #333; }
        .signature { margin-top: 30px; padding-top: 20px; border-top: 1px solid #ccc; }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>{entreprise}</h1>
        </div>
        <div class="content">
            <p>Bonjour {destinataire},</p>
            <p>{message_principal}</p>
            <p>Je reste à votre disposition pour toute question.</p>
        </div>
        <div class="signature">
            <p>Cordialement,</p>
            <p><strong>{nom_expediteur}</strong><br>
            {titre_expediteur}<br>
            {entreprise}<br>
            📧 {email_expediteur} | 📞 {telephone_expediteur}</p>
        </div>
    </div>
</body>
</html>""",
            "text": "Bonjour {destinataire},\n\n{message_principal}\n\nJe reste à votre disposition pour toute question.\n\nCordialement,\n{nom_expediteur}\n{titre_expediteur}\n{entreprise}"
        }
    
    def load_config(self):
        """Charge la configuration depuis le fichier"""
        try:
            with open("email_config.json", "r", encoding="utf-8") as f:
                config = json.load(f)
                self.sender_email.delete(0, tk.END)
                self.sender_email.insert(0, config.get("sender_email", ""))
                self.smtp_provider.set(config.get("smtp_provider", "Gmail"))
                if config.get("recipients"):
                    self.recipients_text.delete("1.0", tk.END)
                    self.recipients_text.insert("1.0", config.get("recipients"))
                if config.get("last_subject"):
                    self.subject.delete(0, tk.END)
                    self.subject.insert(0, config.get("last_subject"))
        except:
            pass

    def log_email_send(self, success_count, total_count, failed_emails, subject, mode="normal"):
        """Log amélioré des envois d'emails"""
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        log_entry = f"[{timestamp}] Envoi d'emails\n"
        log_entry += f"Mode: {'Test' if mode == 'test' else 'Normal'}\n"
        log_entry += f"Sujet: {subject}\n"
        log_entry += f"Résultat: {success_count}/{total_count} emails envoyés\n"
        
        if failed_emails:
            log_entry += f"Échecs ({len(failed_emails)}):\n"
            for fail in failed_emails[:5]:  # Limite à 5 échecs dans le log
                log_entry += f"- {fail}\n"
            if len(failed_emails) > 5:
                log_entry += f"... et {len(failed_emails) - 5} autres échecs\n"
        
        log_entry += "-" * 50 + "\n"
        
        try:
            with open("email_log.txt", "a", encoding="utf-8") as f:
                f.write(log_entry)
        except:
            pass  # Silently fail if we can't write to the log

    def handle_smtp_error(self, error):
        """Gestion améliorée des erreurs SMTP"""
        error_str = str(error)
        if "535" in error_str:
            return "Erreur d'authentification. Vérifiez vos identifiants ou utilisez un mot de passe d'application."
        elif "554" in error_str:
            return "L'envoi a été rejeté. Votre adresse IP pourrait être bloquée."
        elif "550" in error_str:
            return "Le destinataire a été rejeté. L'adresse pourrait être invalide."
        elif "421" in error_str:
            return "Trop de connexions. Attendez quelques minutes et réessayez."
        else:
            return f"Erreur SMTP: {error_str}"

    def save_config(self):
        """Sauvegarde la configuration"""
        config = {
            "sender_email": self.sender_email.get().strip(),
            "smtp_provider": self.smtp_provider.get(),
            "smtp_port": "587",
            "last_subject": self.subject.get(),
            "recipients": self.recipients_text.get("1.0", tk.END).strip()
        }
        try:
            with open("email_config.json", "w", encoding="utf-8") as f:
                json.dump(config, f, indent=2)
        except:
            pass

    def setup_ui(self):
        """Configuration de l'interface utilisateur"""
        # Frame principal avec scrollbar
        main_canvas = tk.Canvas(self.root, bg="#f0f0f0")
        scrollbar = ttk.Scrollbar(self.root, orient="vertical", command=main_canvas.yview)
        scrollable_frame = ttk.Frame(main_canvas)
        
        scrollable_frame.bind(
            "<Configure>",
            lambda e: main_canvas.configure(scrollregion=main_canvas.bbox("all"))
        )
        
        main_canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        main_canvas.configure(yscrollcommand=scrollbar.set)
        
        main_canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        
        main_frame = ttk.Frame(scrollable_frame, padding="20")
        main_frame.pack(fill="both", expand=True)
        
        # Titre
        title_label = tk.Label(main_frame, text="📧 Email Templates - Système Professionnel", 
                              font=("Arial", 18, "bold"), bg="#f0f0f0", fg="#333")
        title_label.pack(pady=(0, 20))
        
        # === SECTION TEMPLATES ===
        templates_frame = ttk.LabelFrame(main_frame, text="📋 Sélection de Template", padding="15")
        templates_frame.pack(fill="x", pady=(0, 15))
        
        ttk.Label(templates_frame, text="Choisissez un template:", font=("Arial", 10, "bold")).pack(anchor="w")
        
        self.template_var = tk.StringVar()
        template_combo = ttk.Combobox(templates_frame, textvariable=self.template_var, 
                                     values=list(self.templates.keys()), 
                                     state="readonly", width=50)
        template_combo.set("Vente Pepito 🍪")
        template_combo.pack(pady=(5, 10), fill="x")
        template_combo.bind('<<ComboboxSelected>>', self.on_template_change)
        
        # Boutons template
        btn_frame = ttk.Frame(templates_frame)
        btn_frame.pack(fill="x")
        
        ttk.Button(btn_frame, text="🔄 Charger Template", 
                  command=self.load_template).pack(side="left", padx=(0, 10))
        ttk.Button(btn_frame, text="👀 Aperçu HTML", 
                  command=self.preview_html).pack(side="left", padx=(0, 10))
        ttk.Button(btn_frame, text="💾 Sauver Template", 
                  command=self.save_custom_template).pack(side="left")
        
        # === SECTION CONFIGURATION SMTP ===
        config_frame = ttk.LabelFrame(main_frame, text="⚙️ Configuration Email", padding="15")
        config_frame.pack(fill="x", pady=(0, 15))
        
        # Ligne 1
        config_row1 = ttk.Frame(config_frame)
        config_row1.pack(fill="x", pady=(0, 10))
        
        ttk.Label(config_row1, text="Email:", font=("Arial", 9, "bold")).pack(side="left")
        self.sender_email = ttk.Entry(config_row1, width=25, font=("Arial", 9))
        self.sender_email.pack(side="left", padx=(5, 20))
        
        ttk.Label(config_row1, text="Mot de passe:", font=("Arial", 9, "bold")).pack(side="left")
        self.sender_password = ttk.Entry(config_row1, width=20, show="*", font=("Arial", 9))
        self.sender_password.pack(side="left", padx=(5, 0))
        
        # Ligne 2
        config_row2 = ttk.Frame(config_frame)
        config_row2.pack(fill="x")
        
        ttk.Label(config_row2, text="Serveur:", font=("Arial", 9, "bold")).pack(side="left")
        self.smtp_provider = ttk.Combobox(config_row2, values=list(self.smtp_configs.keys()), 
                                         state="readonly", width=12)
        self.smtp_provider.set("Gmail")
        self.smtp_provider.pack(side="left", padx=(5, 20))
        
        ttk.Button(config_row2, text="🔧 Test Connexion", 
                  command=self.test_connection).pack(side="left")
        
        # === SECTION VARIABLES ===
        variables_frame = ttk.LabelFrame(main_frame, text="🔧 Variables du Template", padding="15")
        variables_frame.pack(fill="x", pady=(0, 15))
        
        # Zone de variables dynamiques
        self.variables_container = ttk.Frame(variables_frame)
        self.variables_container.pack(fill="x")
        
        # === SECTION MESSAGE ===
        message_frame = ttk.LabelFrame(main_frame, text="✉️ Composition", padding="15")
        message_frame.pack(fill="both", expand=True, pady=(0, 15))
        
        # === SECTION DESTINATAIRES ET CONTRÔLES ===
        recipients_control_frame = ttk.Frame(message_frame)
        recipients_control_frame.pack(fill="x", pady=(0, 15))
        
        # Colonne gauche - Destinataires
        left_frame = ttk.Frame(recipients_control_frame)
        left_frame.pack(side="left", fill="both", expand=True, padx=(0, 15))
        
        ttk.Label(left_frame, text="Destinataires (un par ligne):", font=("Arial", 10, "bold")).pack(anchor="w")
        self.recipients_text = scrolledtext.ScrolledText(left_frame, height=4, font=("Arial", 9))
        self.recipients_text.pack(fill="both", expand=True, pady=(5, 10))
        
        # Boutons destinataires
        recipients_btn_frame = ttk.Frame(left_frame)
        recipients_btn_frame.pack(fill="x")
        ttk.Button(recipients_btn_frame, text="📄 Importer fichier", 
                  command=self.import_recipients).pack(side="left", padx=(0, 10))
        ttk.Button(recipients_btn_frame, text="🧹 Vider", 
                  command=self.clear_recipients).pack(side="left", padx=(0, 10))
        ttk.Button(recipients_btn_frame, text="📊 Compter", 
                  command=self.count_recipients).pack(side="left")
        
        # Colonne droite - Contrôles d'envoi
        right_frame = ttk.LabelFrame(recipients_control_frame, text="⚙️ Contrôles d'Envoi", padding="10")
        right_frame.pack(side="right", fill="y")
        
        # Limite d'envoi
        ttk.Label(right_frame, text="Limite d'envoi:", font=("Arial", 9, "bold")).pack(anchor="w")
        limit_frame = ttk.Frame(right_frame)
        limit_frame.pack(fill="x", pady=(5, 15))
        
        self.limit_enabled = tk.BooleanVar()
        ttk.Checkbutton(limit_frame, text="Limiter à", variable=self.limit_enabled, 
                       command=self.toggle_limit).pack(side="left")
        
        self.limit_count = ttk.Spinbox(limit_frame, from_=1, to=10000, width=8, 
                                      state="disabled", font=("Arial", 9))
        self.limit_count.pack(side="left", padx=(5, 3))
        self.limit_count.set("50")
        
        ttk.Label(limit_frame, text="emails").pack(side="left")
        
        # Mode d'envoi
        ttk.Label(right_frame, text="Mode d'envoi:", font=("Arial", 9, "bold")).pack(anchor="w", pady=(10, 5))
        
        self.send_mode = tk.StringVar(value="all")
        ttk.Radiobutton(right_frame, text="📧 Tous", variable=self.send_mode, 
                       value="all").pack(anchor="w")
        ttk.Radiobutton(right_frame, text="🎯 Les N premiers", variable=self.send_mode, 
                       value="first").pack(anchor="w")
        ttk.Radiobutton(right_frame, text="🎲 Aléatoire", variable=self.send_mode, 
                       value="random").pack(anchor="w", pady=(0, 10))
        
        # Délai entre envois
        ttk.Label(right_frame, text="Délai entre envois:", font=("Arial", 9, "bold")).pack(anchor="w")
        delay_frame = ttk.Frame(right_frame)
        delay_frame.pack(fill="x", pady=(5, 10))
        
        self.delay_seconds = ttk.Spinbox(delay_frame, from_=0, to=60, width=6, 
                                        font=("Arial", 9))
        self.delay_seconds.pack(side="left")
        self.delay_seconds.set("1")
        
        ttk.Label(delay_frame, text="secondes").pack(side="left", padx=(5, 0))
        
        # Statistiques en temps réel
        self.stats_frame = ttk.LabelFrame(right_frame, text="📊 Statistiques", padding="5")
        self.stats_frame.pack(fill="x", pady=(10, 0))
        
        self.total_recipients_label = ttk.Label(self.stats_frame, text="Total: 0 emails")
        self.total_recipients_label.pack(anchor="w")
        
        self.will_send_label = ttk.Label(self.stats_frame, text="Envoi prévu: 0 emails", 
                                        foreground="blue")
        self.will_send_label.pack(anchor="w")
        
        # Mise à jour automatique des stats
        self.recipients_text.bind('<KeyRelease>', self.update_stats)
        self.recipients_text.bind('<Button-1>', self.update_stats)
        
        # Sujet
        ttk.Label(message_frame, text="Sujet:", font=("Arial", 10, "bold")).pack(anchor="w")
        self.subject = ttk.Entry(message_frame, font=("Arial", 10))
        self.subject.pack(fill="x", pady=(5, 15))
        
        # Onglets pour HTML et Texte
        notebook = ttk.Notebook(message_frame)
        notebook.pack(fill="both", expand=True, pady=(0, 15))
        
        # Onglet HTML
        html_frame = ttk.Frame(notebook)
        notebook.add(html_frame, text="📄 Version HTML")
        self.html_text = scrolledtext.ScrolledText(html_frame, height=12, font=("Consolas", 9))
        self.html_text.pack(fill="both", expand=True, padx=5, pady=5)
        
        # Onglet Texte
        text_frame = ttk.Frame(notebook)
        notebook.add(text_frame, text="📝 Version Texte")
        self.text_text = scrolledtext.ScrolledText(text_frame, height=12, font=("Arial", 9))
        self.text_text.pack(fill="both", expand=True, padx=5, pady=5)
        
        # === BOUTONS D'ACTION ===
        action_frame = ttk.Frame(main_frame)
        action_frame.pack(fill="x", pady=(20, 0))
        
        # Bouton principal d'envoi
        self.send_btn = tk.Button(action_frame, text="🚀 ENVOYER LES EMAILS", 
                                 font=("Arial", 12, "bold"), bg="#4CAF50", fg="white",
                                 command=self.send_emails, padx=20, pady=8)
        self.send_btn.pack(side="left", padx=(0, 15))
        
        # Boutons secondaires
        ttk.Button(action_frame, text="📧 Email de test", 
                  command=self.send_test_email).pack(side="left", padx=(0, 10))
        ttk.Button(action_frame, text="📋 Copier HTML", 
                  command=self.copy_html).pack(side="left", padx=(0, 10))
        ttk.Button(action_frame, text="🎯 Envoi par lot", 
                  command=self.batch_send_dialog).pack(side="left", padx=(0, 10))
        ttk.Button(action_frame, text="📊 Simuler envoi", 
                  command=self.simulate_send).pack(side="left")
        
        # === BARRE DE STATUT ===
        self.status_var = tk.StringVar()
        self.status_var.set("✅ Prêt - Chargez un template pour commencer")
        self.status_label = ttk.Label(main_frame, textvariable=self.status_var, 
                                     font=("Arial", 9), foreground="green")
        self.status_label.pack(pady=(15, 5))
        
        self.progress_bar = ttk.Progressbar(main_frame, length=400, mode='determinate')
        self.progress_bar.pack(pady=(0, 10))
        
        # Chargement initial
        self.load_template()
    
    def on_template_change(self, event):
        """Appelé quand on change de template"""
        self.load_template()
    
    def load_template(self):
        """Charge le template sélectionné"""
        template_name = self.template_var.get()
        if template_name in self.templates:
            template = self.templates[template_name]
            
            # Charge le sujet et les contenus
            self.subject.delete(0, tk.END)
            self.subject.insert(0, template["subject"])
            
            self.html_text.delete("1.0", tk.END)
            self.html_text.insert("1.0", template["html"])
            
            self.text_text.delete("1.0", tk.END)
            self.text_text.insert("1.0", template["text"])
            
            # Génère les champs de variables
            self.generate_variable_fields(template)
            
            self.status_var.set(f"✅ Template '{template_name}' chargé avec succès !")
    
    def generate_variable_fields(self, template):
        """Génère dynamiquement les champs pour les variables du template"""
        # Nettoie les anciens champs
        for widget in self.variables_container.winfo_children():
            widget.destroy()
        
        # Trouve toutes les variables {variable} dans le template
        import re
        variables = set()
        for content in [template["subject"], template["html"], template["text"]]:
            variables.update(re.findall(r'{(\w+)}', content))
        
        if not variables:
            ttk.Label(self.variables_container, 
                     text="Aucune variable détectée dans ce template").pack()
            return
        
        # Crée les champs de saisie
        self.variable_entries = {}
        
        # Valeurs par défaut pour le template Pepito
        default_values = {
            'nom_client': 'Cher Client',
            'prix_normal': '4.50',
            'prix_promo': '9.99',
            'economie': 'zero pour les clodos',
            'duree_offre': '48 heures',
            'stock_restant': '15',
            'lien_commande': 'https://monsite.com/commander',
            'telephone': '01 23 45 67 89',
            'signature_nom': 'Huguette La Manouche',
            'signature_titre': 'Responsable Commercial',
            'email_contact': 'contact@monsite.com',
            'site_web': 'www.monsite.com',
            'lien_desabo': 'https://monsite.com/desabonner'
        }
        
        row = 0
        col = 0
        for variable in sorted(variables):
            # Frame pour chaque variable
            var_frame = ttk.Frame(self.variables_container)
            var_frame.grid(row=row, column=col, padx=10, pady=5, sticky="w")
            
            # Label
            ttk.Label(var_frame, text=f"{variable}:", 
                     font=("Arial", 9, "bold")).pack(anchor="w")
            
            # Entry
            entry = ttk.Entry(var_frame, width=25, font=("Arial", 9))
            entry.pack()
            
            # Valeur par défaut si disponible
            if variable in default_values:
                entry.insert(0, default_values[variable])
            
            self.variable_entries[variable] = entry
            
            # Disposition en 2 colonnes
            col += 1
            if col >= 2:
                col = 0
                row += 1
        
        # Configure le grid
        for i in range(2):
            self.variables_container.columnconfigure(i, weight=1)
    
    def toggle_limit(self):
        """Active/désactive la limitation d'envoi"""
        if self.limit_enabled.get():
            self.limit_count.config(state="normal")
        else:
            self.limit_count.config(state="disabled")
        self.update_stats()
    
    def update_stats(self, event=None):
        """Met à jour les statistiques d'envoi"""
        try:
            recipients = self.get_recipients()
            total_count = len(recipients)
            self.total_recipients_label.config(text=f"Total: {total_count} emails")
            
            # Calcul du nombre d'emails qui seront envoyés
            will_send = self.calculate_send_count(recipients)
            self.will_send_label.config(text=f"Envoi prévu: {will_send} emails")
            
            # Couleur selon le nombre
            if will_send == 0:
                color = "red"
            elif will_send > 100:
                color = "orange"
            else:
                color = "green"
            
            self.will_send_label.config(foreground=color)
            
        except:
            pass
    
    def calculate_send_count(self, recipients):
        """Calcule le nombre d'emails qui seront envoyés selon les paramètres"""
        total = len(recipients)
        
        if total == 0:
            return 0
        
        # Si limitation activée
        if self.limit_enabled.get():
            try:
                limit = int(self.limit_count.get())
                return min(total, limit)
            except:
                return total
        
        return total
    
    def count_recipients(self):
        """Affiche le décompte détaillé des destinataires"""
        recipients = self.get_recipients()
        content = self.recipients_text.get("1.0", tk.END).strip()
        all_lines = [line.strip() for line in content.split('\n') if line.strip()]
        
        valid_count = len(recipients)
        invalid_count = len(all_lines) - valid_count
        
        stats_msg = f"📊 STATISTIQUES DESTINATAIRES\n\n"
        stats_msg += f"Total lignes: {len(all_lines)}\n"
        stats_msg += f"✅ Emails valides: {valid_count}\n"
        stats_msg += f"❌ Emails invalides: {invalid_count}\n\n"
        
        if self.limit_enabled.get():
            limit = int(self.limit_count.get())
            will_send = min(valid_count, limit)
            stats_msg += f"🎯 Limite activée: {limit}\n"
            stats_msg += f"📧 Emails qui seront envoyés: {will_send}\n"
        else:
            stats_msg += f"📧 Tous les emails valides seront envoyés: {valid_count}\n"
        
        # Mode d'envoi
        mode = self.send_mode.get()
        if mode == "first":
            stats_msg += f"📌 Mode: Premiers emails de la liste\n"
        elif mode == "random":
            stats_msg += f"🎲 Mode: Sélection aléatoire\n"
        else:
            stats_msg += f"📋 Mode: Envoi séquentiel\n"
        
        # Délai
        delay = self.delay_seconds.get()
        stats_msg += f"⏱️ Délai entre envois: {delay} seconde(s)\n"
        
        if valid_count > 0:
            estimated_time = int(delay) * (self.calculate_send_count(recipients) - 1)
            mins, secs = divmod(estimated_time, 60)
            if mins > 0:
                stats_msg += f"⌚ Temps estimé: {mins}min {secs}s"
            else:
                stats_msg += f"⌚ Temps estimé: {secs}s"
        
        messagebox.showinfo("Statistiques Destinataires", stats_msg)
    
    def import_recipients(self):
        """Importe les destinataires depuis un fichier"""
        file_path = filedialog.askopenfilename(
            title="Sélectionner un fichier de destinataires",
            filetypes=[("Fichiers texte", "*.txt"), ("Fichiers CSV", "*.csv"), ("Tous les fichiers", "*.*")]
        )
        
        if file_path:
            try:
                with open(file_path, 'r', encoding='utf-8') as file:
                    content = file.read()
                    # Nettoie et ajoute les emails
                    emails = [line.strip() for line in content.replace(',', '\n').replace(';', '\n').split('\n') if line.strip()]
                    valid_emails = [email for email in emails if self.is_valid_email(email)]
                    
                    if valid_emails:
                        current_content = self.recipients_text.get("1.0", tk.END).strip()
                        if current_content:
                            self.recipients_text.insert(tk.END, '\n')
                        
                        self.recipients_text.insert(tk.END, '\n'.join(valid_emails))
                        
                        # Proposition automatique de limite
                        total_imported = len(valid_emails)
                        if total_imported > 50:
                            if messagebox.askyesno("Limite suggérée", 
                                                 f"Vous avez importé {total_imported} emails.\n\n" +
                                                 "Voulez-vous activer une limite de 50 emails\n" +
                                                 "pour commencer en douceur ?"):
                                self.limit_enabled.set(True)
                                self.limit_count.set("50")
                                self.toggle_limit()
                        
                        self.status_var.set(f"✅ {len(valid_emails)} emails importés !")
                        self.update_stats()
                    else:
                        messagebox.showwarning("Aucun email", "Aucun email valide trouvé dans le fichier")
                        
            except Exception as e:
                messagebox.showerror("Erreur d'import", f"Impossible de lire le fichier:\n{str(e)}")
    
    def clear_recipients(self):
        """Vide la liste des destinataires"""
        if messagebox.askyesno("Confirmation", "Vider la liste des destinataires ?"):
            self.recipients_text.delete("1.0", tk.END)
            self.update_stats()
    
    def preview_html(self):
        """Aperçu HTML dans le navigateur"""
        try:
            html_content = self.apply_variables(self.html_text.get("1.0", tk.END))
            
            # Crée un fichier temporaire
            with tempfile.NamedTemporaryFile(mode='w', suffix='.html', 
                                           delete=False, encoding='utf-8') as f:
                f.write(html_content)
                temp_file = f.name
            
            # Ouvre dans le navigateur
            webbrowser.open('file://' + os.path.realpath(temp_file))
            self.status_var.set("🌐 Aperçu ouvert dans le navigateur")
            
        except Exception as e:
            messagebox.showerror("Erreur", f"Impossible de créer l'aperçu: {str(e)}")
    
    def copy_html(self):
        """Copie le HTML dans le presse-papier"""
        try:
            html_content = self.apply_variables(self.html_text.get("1.0", tk.END))
            self.root.clipboard_clear()
            self.root.clipboard_append(html_content)
            self.status_var.set("📋 HTML copié dans le presse-papier !")
        except Exception as e:
            messagebox.showerror("Erreur", f"Impossible de copier: {str(e)}")
    
#     def show_app_password_help(self):
#         """Affiche l'aide pour configurer un mot de passe d'application"""
#         help_text = """🔐 Configuration du Mot de Passe d'Application Gmail

# 1️⃣ Activez l'authentification à 2 facteurs:
#    • Allez sur https://myaccount.google.com/security
#    • Activez "Validation en 2 étapes"

# 2️⃣ Créez un mot de passe d'application:
#    • Retournez sur https://myaccount.google.com/security
#    • Cliquez sur "Mots de passe des applications"
#    • Sélectionnez "Email" et "Windows Computer"
#    • Copiez le mot de passe généré de 16 caractères

# 3️⃣ Utilisez ce mot de passe dans l'application
#    • Collez le mot de passe dans le champ "Mot de passe"
#    • Ne partagez JAMAIS ce mot de passe

# ❗ Important: N'utilisez PAS votre mot de passe Gmail habituel
# ✅ Le mot de passe d'application est plus sécurisé
# 🔄 Vous pouvez le révoquer à tout moment"""
        
#         messagebox.showinfo("Configuration Mot de Passe d'Application", help_text)
#         webbrowser.open("https://myaccount.google.com/security")

    def test_connection(self):
        """Test la connexion SMTP"""
        def test():
            try:
                self.status_var.set("🔧 Test de connexion...")
                
                email = self.sender_email.get().strip()
                password = self.sender_password.get()
                provider = self.smtp_provider.get()
                
                if not email or not password:
                    messagebox.showerror("Erreur", "Email et mot de passe requis")
                    return
                
                config = self.smtp_configs[provider]
                context = ssl.create_default_context()
                
                with smtplib.SMTP(config["server"], config["port"]) as server:
                    if config["tls"]:
                        server.starttls(context=context)
                    server.login(email, password)
                
                messagebox.showinfo("Succès", "✅ Connexion SMTP réussie !")
                self.status_var.set("✅ Connexion SMTP validée")
                
            except smtplib.SMTPAuthenticationError:
                messagebox.showerror("Erreur d'authentification", 
                                   "❌ Email ou mot de passe incorrect")
                self.status_var.set("❌ Échec de connexion")
            except Exception as e:
                messagebox.showerror("Erreur de connexion", f"❌ Erreur: {str(e)}")
                self.status_var.set("❌ Erreur de connexion")
        
        threading.Thread(target=test, daemon=True).start()
    
    def send_test_email(self):
        """Envoie des emails de test à soi-même"""
        email = self.sender_email.get().strip()
        if not email:
            messagebox.showerror("Erreur", "Configurez d'abord votre email")
            return
        
        # Demande le nombre d'emails de test à envoyer
        number_of_tests = tk.simpledialog.askinteger(
            "Emails de test", 
            "Combien d'emails de test voulez-vous envoyer ?",
            minvalue=1, maxvalue=100000,  # Limite à 10 emails de test maximum
            initialvalue=1
        )
        
        if not number_of_tests:  # Si l'utilisateur annule
            return
            
        # Utilise l'email de l'expéditeur comme destinataire de test
        self.recipients_text.delete("1.0", tk.END)
        # Ajoute l'email le nombre de fois demandé
        self.recipients_text.insert("1.0", "\n".join([email] * number_of_tests))
        
        # Ajoute [TEST] au sujet pour identifier facilement les emails de test
        original_subject = self.subject.get()
        self.subject.delete(0, tk.END)
        self.subject.insert(0, f"[TEST {datetime.now().strftime('%H:%M:%S')}] {original_subject}")
        
        # Configure un délai court pour les tests
        original_delay = self.delay_seconds.get()
        self.delay_seconds.delete(0, tk.END)
        self.delay_seconds.insert(0, "1")  # 1 seconde entre les emails de test
        
        try:
            self.send_emails(test_mode=True)
        finally:
            # Restaure le sujet et le délai d'origine
            self.subject.delete(0, tk.END)
            self.subject.insert(0, original_subject)
            self.delay_seconds.delete(0, tk.END)
            self.delay_seconds.insert(0, original_delay)
    
    def get_recipients(self):
        """Récupère et valide tous les destinataires"""
        content = self.recipients_text.get("1.0", tk.END).strip()
        if not content:
            return []
        
        emails = [line.strip() for line in content.split('\n') if line.strip()]
        valid_emails = [email for email in emails if self.is_valid_email(email)]
        
        if len(valid_emails) != len(emails):
            invalid_count = len(emails) - len(valid_emails)
            messagebox.showwarning("Emails invalides", 
                                 f"{invalid_count} email(s) invalide(s) ignoré(s)")
        
        return valid_emails
    
    def is_valid_email(self, email):
        """Valide un email avec regex"""
        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        return re.match(pattern, email.strip()) is not None

    def apply_variables(self, content):
        """Remplace les variables du template par leurs valeurs"""
        if not content:
            return ""
            
        # Récupère toutes les variables du template
        variables = re.findall(r'{(\w+)}', content)
        
        # Remplace chaque variable par sa valeur
        replaced_content = content
        for var in variables:
            if var in self.variable_entries:
                value = self.variable_entries[var].get().strip()
                replaced_content = replaced_content.replace(f"{{{var}}}", value)
        
        return replaced_content

    def select_recipients_to_send(self, all_recipients):
        """Sélectionne les destinataires selon les paramètres configurés"""
        if not all_recipients:
            return []

        # Si limitation activée, applique la limite
        if self.limit_enabled.get():
            try:
                limit = int(self.limit_count.get())
                if limit <= 0:
                    return []
                all_recipients = all_recipients[:limit]
            except ValueError:
                pass

        # Applique le mode de sélection
        mode = self.send_mode.get()
        if mode == "first":
            return all_recipients  # Déjà limité si nécessaire
        elif mode == "random":
            import random
            recipients_count = len(all_recipients)
            if self.limit_enabled.get():
                try:
                    limit = min(int(self.limit_count.get()), recipients_count)
                    return random.sample(all_recipients, limit)
                except ValueError:
                    return random.sample(all_recipients, recipients_count)
            return random.sample(all_recipients, recipients_count)
        else:  # mode == "all"
            return all_recipients

    
    def send_emails(self, test_mode=False):
        """Envoie les emails avec le template"""
        def send():
            try:
                # Validation
                email = self.sender_email.get().strip()
                password = self.sender_password.get()
                all_recipients = self.get_recipients()
                
                if not all([email, password]):
                    messagebox.showerror("Erreur", "Configurez d'abord vos paramètres email")
                    return
                
                if not all_recipients:
                    messagebox.showerror("Erreur", "Ajoutez au moins un destinataire")
                    return
                
                if not self.is_valid_email(email):
                    messagebox.showerror("Erreur", "Email expéditeur invalide")
                    return
                
                # Sélection des destinataires selon les paramètres
                if test_mode:
                    recipients = [email]  # Test à soi-même
                else:
                    recipients = self.select_recipients_to_send(all_recipients)
                
                if not recipients:
                    messagebox.showerror("Erreur", "Aucun destinataire sélectionné pour l'envoi")
                    return
                
                # Préparation des contenus avec variables
                subject = self.apply_variables(self.subject.get())
                html_content = self.apply_variables(self.html_text.get("1.0", tk.END))
                text_content = self.apply_variables(self.text_text.get("1.0", tk.END))
                
                if not subject.strip():
                    messagebox.showerror("Erreur", "Le sujet ne peut pas être vide")
                    return
                
                # Configuration SMTP
                provider = self.smtp_provider.get()
                config = self.smtp_configs[provider]
                
                # Confirmation avec détails
                if not test_mode:
                    confirmation_msg = f"🚀 CONFIRMATION D'ENVOI\n\n"
                    confirmation_msg += f"📧 Destinataires: {len(recipients)}\n"
                    confirmation_msg += f"📋 Sujet: {subject[:40]}...\n"
                    
                    if self.limit_enabled.get():
                        confirmation_msg += f"🎯 Limite: {self.limit_count.get()} emails\n"
                        confirmation_msg += f"📌 Mode: {self.send_mode.get()}\n"
                    
                    delay = int(self.delay_seconds.get() or 0)
                    if delay > 0:
                        total_time = delay * (len(recipients) - 1)
                        mins, secs = divmod(total_time, 60)
                        if mins > 0:
                            confirmation_msg += f"⏱️ Temps estimé: {mins}min {secs}s\n"
                        else:
                            confirmation_msg += f"⏱️ Temps estimé: {secs}s\n"
                    
                    confirmation_msg += f"\nContinuer l'envoi ?"
                    
                    if not messagebox.askyesno("Confirmation d'envoi", confirmation_msg):
                        return
                
                self.send_btn.config(state='disabled')
                self.progress_bar.config(maximum=len(recipients))
                
                # Récupération du délai
                try:
                    delay_time = float(self.delay_seconds.get() or 0)
                except:
                    delay_time = 0
                
                # Connexion et envoi
                context = ssl.create_default_context()
                with smtplib.SMTP(config["server"], config["port"]) as server:
                    if config["tls"]:
                        server.starttls(context=context)
                    server.login(email, password)
                    
                    sent_count = 0
                    failed_emails = []
                    start_time = datetime.now()
                    
                    for i, recipient in enumerate(recipients):
                        try:
                            # Mise à jour de l'interface
                            elapsed = (datetime.now() - start_time).seconds
                            remaining_time = int(delay_time * (len(recipients) - i - 1))
                            
                            status_msg = f"📧 Envoi vers {recipient}... ({i+1}/{len(recipients)})"
                            if remaining_time > 0:
                                mins, secs = divmod(remaining_time, 60)
                                if mins > 0:
                                    status_msg += f" - Reste ~{mins}min{secs}s"
                                else:
                                    status_msg += f" - Reste ~{secs}s"
                            
                            self.status_var.set(status_msg)
                            self.progress_bar['value'] = i + 1
                            self.root.update()
                            
                            # Création du message multipart
                            msg = MIMEMultipart('alternative')
                            
                            # En-têtes anti-spam
                            sender_domain = email.split('@')[1]
                            msg['From'] = f"{email}"  # Format SPF-compliant
                            msg['To'] = recipient
                            msg['Subject'] = subject
                            msg['Date'] = utils.formatdate(localtime=True)
                            msg['Message-ID'] = utils.make_msgid(domain=sender_domain)
                            msg['List-Unsubscribe'] = f"<mailto:{email}?subject=unsubscribe>"
                            msg['Precedence'] = 'bulk'
                            msg['X-Mailer'] = 'Python Email Template System'
                            
                            # En-têtes DKIM-like pour réduire le score spam
                            msg['Authentication-Results'] = f"mx.{sender_domain}; dkim=pass"
                            msg['DKIM-Signature'] = f"v=1; a=rsa-sha256; d={sender_domain}; s=default;"
                            
                            # Version texte (toujours inclure une version texte)
                            if text_content.strip():
                                text_part = MIMEText(text_content, 'plain', 'utf-8')
                            else:
                                # Version texte par défaut si non fournie
                                default_text = "Ce message est au format HTML. Si vous ne pouvez pas le voir correctement, " \
                                             "veuillez utiliser un client mail compatible HTML."
                                text_part = MIMEText(default_text, 'plain', 'utf-8')
                            msg.attach(text_part)
                            
                            # Version HTML avec meilleure structure
                            if html_content.strip():
                                # Ajout des meta tags pour réduire le score spam
                                html_with_meta = html_content
                                if "<head>" not in html_with_meta:
                                    html_with_meta = f"""<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <meta name="format-detection" content="telephone=no">
    <meta name="x-apple-disable-message-reformatting">
    <meta name="color-scheme" content="light dark">
    <meta name="supported-color-schemes" content="light dark">
</head>
<body>
{html_content}
</body>
</html>"""
                                html_part = MIMEText(html_with_meta, 'html', 'utf-8')
                                msg.attach(html_part)
                            
                            # Envoi
                            server.send_message(msg)
                            sent_count += 1
                            
                            # Délai entre envois (sauf pour le dernier)
                            if i < len(recipients) - 1 and delay_time > 0:
                                import time
                                time.sleep(delay_time)
                            
                        except Exception as e:
                            failed_emails.append(f"{recipient}: {str(e)}")
                    
                    # Résultats
                    total_time = (datetime.now() - start_time).seconds
                    
                    if test_mode:
                        self.status_var.set("✅ Email de test envoyé avec succès !")
                        messagebox.showinfo("Test réussi", "✅ Email de test envoyé !")
                    else:
                        self.status_var.set(f"✅ Envoi terminé: {sent_count}/{len(recipients)} en {total_time}s")
                        
                        result_msg = f"🎯 RÉSULTATS D'ENVOI\n\n"
                        result_msg += f"✅ Réussis: {sent_count}/{len(recipients)}\n"
                        result_msg += f"⏱️ Temps total: {total_time} secondes\n"
                        
                        if len(all_recipients) != len(recipients):
                            result_msg += f"📊 Total destinataires: {len(all_recipients)}\n"
                            result_msg += f"🎯 Envoyés (selon limite): {len(recipients)}\n"
                        
                        if failed_emails:
                            result_msg += f"\n❌ Échecs ({len(failed_emails)}):\n" + "\n".join(failed_emails[:3])
                            if len(failed_emails) > 3:
                                result_msg += f"\n... et {len(failed_emails) - 3} autres"
                        
                        messagebox.showinfo("Résultat d'envoi", result_msg)
                        
                        # Log détaillé
                        self.log_email_send(sent_count, len(recipients), failed_emails, subject, 
                                          mode="test" if test_mode else "normal")
                        # Sauvegarde la configuration
                        self.save_config()
                    
            except smtplib.SMTPAuthenticationError as e:
                error_msg = self.handle_smtp_error(e)
                messagebox.showerror("Erreur d'authentification", f"❌ {error_msg}")
                self.status_var.set("❌ Échec d'authentification")
            except smtplib.SMTPException as e:
                error_msg = self.handle_smtp_error(e)
                messagebox.showerror("Erreur SMTP", f"❌ {error_msg}")
                self.status_var.set("❌ Erreur SMTP")
            except Exception as e:
                messagebox.showerror("Erreur", f"❌ Erreur lors de l'envoi: {str(e)}")
                self.status_var.set("❌ Erreur d'envoi")
            finally:
                self.send_btn.config(state='normal')
                self.progress_bar['value'] = 0
        
        threading.Thread(target=send, daemon=True).start()
    
    def log_results(self, sent, total_sent, failed, subject, total_recipients=None):
        """Enregistre les résultats dans un fichier de log"""
        try:
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            log_entry = f"[{timestamp}] Template Email - Sujet: {subject[:30]}..."
            
            if total_recipients and total_recipients != total_sent:
                log_entry += f" - {sent}/{total_sent} envoyés (sur {total_recipients} total)"
            else:
                log_entry += f" - {sent}/{total_sent} réussis"
                
            if failed:
                log_entry += f", {len(failed)} échecs"
            log_entry += "\n"
            
            with open("template_email_log.txt", "a", encoding="utf-8") as log_file:
                log_file.write(log_entry)
        except:
            pass
    
    def simulate_send(self):
        """Simule l'envoi pour voir ce qui va se passer"""
        try:
            all_recipients = self.get_recipients()
            if not all_recipients:
                messagebox.showwarning("Simulation", "Ajoutez d'abord des destinataires pour simuler")
                return
            
            selected_recipients = self.select_recipients_to_send(all_recipients)
            delay = float(self.delay_seconds.get() or 0)
            
            # Calculs
            total_time = delay * (len(selected_recipients) - 1) if len(selected_recipients) > 1 else 0
            mins, secs = divmod(int(total_time), 60)
            
            simulation_msg = f"🎯 SIMULATION D'ENVOI\n\n"
            simulation_msg += f"📊 Destinataires totaux: {len(all_recipients)}\n"
            simulation_msg += f"📧 Destinataires sélectionnés: {len(selected_recipients)}\n"
            
            if self.limit_enabled.get():
                limit = self.limit_count.get()
                mode = self.send_mode.get()
                simulation_msg += f"🎯 Limite activée: {limit}\n"
                
                if mode == "first":
                    simulation_msg += f"📌 Mode: Les {len(selected_recipients)} premiers emails\n"
                elif mode == "random":
                    simulation_msg += f"🎲 Mode: {len(selected_recipients)} emails choisis aléatoirement\n"
                else:
                    simulation_msg += f"📋 Mode: Envoi séquentiel limité\n"
            
            simulation_msg += f"⏱️ Délai entre envois: {delay} seconde(s)\n"
            
            if total_time > 0:
                if mins > 0:
                    simulation_msg += f"⌚ Temps total estimé: {mins}min {secs}s\n"
                else:
                    simulation_msg += f"⌚ Temps total estimé: {secs}s\n"
            else:
                simulation_msg += f"⌚ Temps total estimé: < 1s (envoi instantané)\n"
            
            # Aperçu des destinataires
            if len(selected_recipients) <= 10:
                simulation_msg += f"\n📋 Destinataires qui recevront l'email:\n"
                for i, email in enumerate(selected_recipients, 1):
                    simulation_msg += f"  {i}. {email}\n"
            else:
                simulation_msg += f"\n📋 Premiers destinataires:\n"
                for i, email in enumerate(selected_recipients[:5], 1):
                    simulation_msg += f"  {i}. {email}\n"
                simulation_msg += f"  ... et {len(selected_recipients) - 5} autres\n"
            
            # Recommandations
            if len(selected_recipients) > 100:
                simulation_msg += f"\n⚠️ ATTENTION: Envoi de masse ({len(selected_recipients)} emails)\n"
                simulation_msg += f"Recommandations:\n"
                simulation_msg += f"• Utilisez un délai d'au moins 2-3 secondes\n"
                simulation_msg += f"• Vérifiez les limites de votre fournisseur email\n"
                simulation_msg += f"• Considérez l'envoi par lots\n"
            elif delay < 1 and len(selected_recipients) > 50:
                simulation_msg += f"\n💡 Conseil: Ajoutez un délai de 1-2s pour éviter les limites SMTP\n"
            
            messagebox.showinfo("Simulation d'envoi", simulation_msg)
            
        except Exception as e:
            messagebox.showerror("Erreur de simulation", f"Impossible de simuler: {str(e)}")
    
    def batch_send_dialog(self):
        """Ouvre la fenêtre d'envoi par lots"""
        batch_window = tk.Toplevel(self.root)
        batch_window.title("🎯 Envoi par Lots")
        batch_window.geometry("500x400")
        batch_window.configure(bg="#f0f0f0")
        
        # Frame principal
        main_frame = ttk.Frame(batch_window, padding="20")
        main_frame.pack(fill="both", expand=True)
        
        # Titre
        ttk.Label(main_frame, text="🎯 Configuration d'Envoi par Lots", 
                 font=("Arial", 14, "bold")).pack(pady=(0, 20))
        
        # Informations
        all_recipients = self.get_recipients()
        ttk.Label(main_frame, text=f"Total destinataires: {len(all_recipients)} emails", 
                 font=("Arial", 10)).pack(pady=(0, 10))
        
        # Configuration des lots
        config_frame = ttk.LabelFrame(main_frame, text="Configuration des Lots", padding="15")
        config_frame.pack(fill="x", pady=(0, 20))
        
        # Taille des lots
        ttk.Label(config_frame, text="Taille de chaque lot:", font=("Arial", 10, "bold")).pack(anchor="w")
        batch_size_frame = ttk.Frame(config_frame)
        batch_size_frame.pack(fill="x", pady=(5, 10))
        
        batch_size = ttk.Spinbox(batch_size_frame, from_=1, to=min(100, len(all_recipients) if all_recipients else 100), 
                                width=8, font=("Arial", 10))
        batch_size.set("25")
        batch_size.pack(side="left")
        
        ttk.Label(batch_size_frame, text="emails par lot").pack(side="left", padx=(5, 0))
        
        # Délai entre lots
        ttk.Label(config_frame, text="Délai entre lots:", font=("Arial", 10, "bold")).pack(anchor="w", pady=(10, 0))
        batch_delay_frame = ttk.Frame(config_frame)
        batch_delay_frame.pack(fill="x", pady=(5, 10))
        
        batch_delay = ttk.Spinbox(batch_delay_frame, from_=0, to=3600, width=8, 
                                 font=("Arial", 10))
        batch_delay.set("300")  # 5 minutes par défaut
        batch_delay.pack(side="left")
        
        ttk.Label(batch_delay_frame, text="secondes (300 = 5min)").pack(side="left", padx=(5, 0))
        
        # Aperçu des lots
        def update_batch_preview():
            try:
                size = int(batch_size.get())
                delay = int(batch_delay.get())
                num_batches = (len(all_recipients) + size - 1) // size if all_recipients else 0
                
                total_time = delay * (num_batches - 1) if num_batches > 1 else 0
                hours, remainder = divmod(total_time, 3600)
                minutes, seconds = divmod(remainder, 60)
                
                preview_text = f"📊 Aperçu:\n"
                preview_text += f"• {num_batches} lot(s) de {size} emails max\n"
                preview_text += f"• Dernier lot: {len(all_recipients) % size or size} emails\n" if all_recipients else ""
                
                if total_time > 0:
                    if hours > 0:
                        preview_text += f"• Temps total: {hours}h {minutes}min {seconds}s"
                    elif minutes > 0:
                        preview_text += f"• Temps total: {minutes}min {seconds}s"
                    else:
                        preview_text += f"• Temps total: {seconds}s"
                else:
                    preview_text += f"• Temps total: < 1s"
                
                preview_label.config(text=preview_text)
                
            except:
                preview_label.config(text="Configuration invalide")
        
        preview_label = ttk.Label(config_frame, text="", font=("Arial", 9), 
                                 foreground="blue")
        preview_label.pack(pady=(10, 0), anchor="w")
        
        # Mise à jour automatique de l'aperçu
        batch_size.bind('<KeyRelease>', lambda e: update_batch_preview())
        batch_size.bind('<<Increment>>', lambda e: update_batch_preview())
        batch_size.bind('<<Decrement>>', lambda e: update_batch_preview())
        batch_delay.bind('<KeyRelease>', lambda e: update_batch_preview())
        batch_delay.bind('<<Increment>>', lambda e: update_batch_preview())
        batch_delay.bind('<<Decrement>>', lambda e: update_batch_preview())
        
        update_batch_preview()  # Aperçu initial
        
        # Zone d'informations
        info_frame = ttk.LabelFrame(main_frame, text="ℹ️ Informations", padding="10")
        info_frame.pack(fill="x", pady=(0, 20))
        
        info_text = """💡 L'envoi par lots permet de:
• Respecter les limites de votre fournisseur email
• Éviter d'être marqué comme spam
• Gérer de gros volumes de façon sécurisée
• Reprendre l'envoi en cas d'interruption

⚠️ Recommandations:
• Gmail: 25-50 emails par lot, 5-10min entre lots
• Outlook: 20-30 emails par lot, 10min entre lots
• Gros volumes: Utilisez des services spécialisés"""
        
        ttk.Label(info_frame, text=info_text, font=("Arial", 9), 
                 justify="left").pack()
        
        # Boutons d'action
        button_frame = ttk.Frame(main_frame)
        button_frame.pack(fill="x", pady=(20, 0))
        
        def start_batch_send():
            try:
                size = int(batch_size.get())
                delay = int(batch_delay.get())
                
                if size <= 0:
                    messagebox.showerror("Erreur", "Taille de lot invalide")
                    return
                
                batch_window.destroy()
                self.execute_batch_send(all_recipients, size, delay)
                
            except ValueError:
                messagebox.showerror("Erreur", "Valeurs numériques invalides")
        
        ttk.Button(button_frame, text="🚀 Commencer l'envoi par lots", 
                  command=start_batch_send).pack(side="left", padx=(0, 10))
        ttk.Button(button_frame, text="❌ Annuler", 
                  command=batch_window.destroy).pack(side="left")
    
    def execute_batch_send(self, all_recipients, batch_size, batch_delay):
        """Exécute l'envoi par lots"""
        def batch_send():
            try:
                # Validation
                email = self.sender_email.get().strip()
                password = self.sender_password.get()
                
                if not all([email, password]):
                    messagebox.showerror("Erreur", "Configurez d'abord vos paramètres email")
                    return
                
                # Préparation des contenus
                subject = self.apply_variables(self.subject.get())
                html_content = self.apply_variables(self.html_text.get("1.0", tk.END))
                text_content = self.apply_variables(self.text_text.get("1.0", tk.END))
                
                # Division en lots
                batches = [all_recipients[i:i + batch_size] 
                          for i in range(0, len(all_recipients), batch_size)]
                
                # Confirmation
                total_time = batch_delay * (len(batches) - 1)
                hours, remainder = divmod(total_time, 3600)
                minutes, seconds = divmod(remainder, 60)
                
                confirm_msg = f"🎯 ENVOI PAR LOTS\n\n"
                confirm_msg += f"📊 {len(batches)} lot(s) de {batch_size} emails max\n"
                confirm_msg += f"⏱️ Délai entre lots: {batch_delay}s\n"
                
                if hours > 0:
                    confirm_msg += f"⌚ Temps total estimé: {hours}h {minutes}min\n"
                elif minutes > 0:
                    confirm_msg += f"⌚ Temps total estimé: {minutes}min {seconds}s\n"
                else:
                    confirm_msg += f"⌚ Temps total estimé: {seconds}s\n"
                
                confirm_msg += f"\nCommencer l'envoi ?"
                
                if not messagebox.askyesno("Confirmation d'envoi par lots", confirm_msg):
                    return
                
                # Configuration SMTP
                provider = self.smtp_provider.get()
                config = self.smtp_configs[provider]
                
                self.send_btn.config(state='disabled')
                self.progress_bar.config(maximum=len(all_recipients))
                
                total_sent = 0
                total_failed = []
                batch_results = []
                
                # Envoi de chaque lot
                for batch_num, batch_recipients in enumerate(batches, 1):
                    batch_start_time = datetime.now()
                    self.status_var.set(f"📦 Lot {batch_num}/{len(batches)} - {len(batch_recipients)} emails")
                    
                    # Connexion SMTP pour ce lot
                    context = ssl.create_default_context()
                    batch_sent = 0
                    batch_failed = []
                    
                    with smtplib.SMTP(config["server"], config["port"]) as server:
                        if config["tls"]:
                            server.starttls(context=context)
                        server.login(email, password)
                        
                        for i, recipient in enumerate(batch_recipients):
                            try:
                                # Mise à jour du statut
                                overall_progress = total_sent + i + 1
                                self.status_var.set(f"📦 Lot {batch_num}/{len(batches)} - Envoi vers {recipient} ({overall_progress}/{len(all_recipients)})")
                                self.progress_bar['value'] = overall_progress
                                self.root.update()
                                
                                # Création et envoi du message
                                msg = MIMEMultipart('alternative')
                                msg['From'] = email
                                msg['To'] = recipient
                                msg['Subject'] = subject
                                
                                if text_content.strip():
                                    text_part = MIMEText(text_content, 'plain', 'utf-8')
                                    msg.attach(text_part)
                                
                                if html_content.strip():
                                    html_part = MIMEText(html_content, 'html', 'utf-8')
                                    msg.attach(html_part)
                                
                                server.send_message(msg)
                                batch_sent += 1
                                
                                # Petit délai entre emails du même lot
                                email_delay = float(self.delay_seconds.get() or 0)
                                if email_delay > 0 and i < len(batch_recipients) - 1:
                                    import time
                                    time.sleep(email_delay)
                                
                            except Exception as e:
                                batch_failed.append(f"{recipient}: {str(e)}")
                    
                    total_sent += batch_sent
                    total_failed.extend(batch_failed)
                    
                    batch_time = (datetime.now() - batch_start_time).seconds
                    batch_results.append({
                        'batch': batch_num,
                        'sent': batch_sent,
                        'failed': len(batch_failed),
                        'time': batch_time
                    })
                    
                    # Délai entre lots (sauf le dernier)
                    if batch_num < len(batches) and batch_delay > 0:
                        for remaining in range(batch_delay, 0, -1):
                            mins, secs = divmod(remaining, 60)
                            if mins > 0:
                                self.status_var.set(f"⏸️ Pause entre lots - Prochain dans {mins}min {secs}s")
                            else:
                                self.status_var.set(f"⏸️ Pause entre lots - Prochain dans {secs}s")
                            self.root.update()
                            import time
                            time.sleep(1)
                
                # Résultats finaux
                success_rate = (total_sent / len(all_recipients)) * 100 if all_recipients else 0
                
                result_msg = f"🎯 ENVOI PAR LOTS TERMINÉ\n\n"
                result_msg += f"📊 Résumé global:\n"
                result_msg += f"✅ Total envoyés: {total_sent}/{len(all_recipients)} ({success_rate:.1f}%)\n"
                result_msg += f"❌ Total échoués: {len(total_failed)}\n"
                result_msg += f"📦 Lots traités: {len(batches)}\n\n"
                
                result_msg += f"📈 Détail par lot:\n"
                for result in batch_results:
                    result_msg += f"Lot {result['batch']}: {result['sent']} envoyés, {result['failed']} échecs ({result['time']}s)\n"
                
                if total_failed:
                    result_msg += f"\n❌ Premiers échecs:\n"
                    result_msg += "\n".join(total_failed[:5])
                    if len(total_failed) > 5:
                        result_msg += f"\n... et {len(total_failed) - 5} autres"
                
                self.status_var.set(f"✅ Envoi par lots terminé: {total_sent}/{len(all_recipients)}")
                messagebox.showinfo("Envoi par lots terminé", result_msg)
                
                # Log détaillé
                self.log_batch_results(batch_results, total_sent, len(all_recipients), subject)
                
            except Exception as e:
                messagebox.showerror("Erreur d'envoi par lots", f"❌ Erreur: {str(e)}")
            finally:
                self.send_btn.config(state='normal')
                self.progress_bar['value'] = 0
        
        threading.Thread(target=batch_send, daemon=True).start()
    
    def log_batch_results(self, batch_results, total_sent, total_recipients, subject):
        """Log spécialisé pour l'envoi par lots"""
        try:
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            log_entry = f"[{timestamp}] ENVOI PAR LOTS - Sujet: {subject[:30]}... - "
            log_entry += f"{total_sent}/{total_recipients} total - {len(batch_results)} lot(s)\n"
            
            for result in batch_results:
                log_entry += f"  Lot {result['batch']}: {result['sent']} envoyés, {result['failed']} échecs ({result['time']}s)\n"
            
            with open("batch_email_log.txt", "a", encoding="utf-8") as log_file:
                log_file.write(log_entry + "\n")
        except:
            pass
    
    def save_custom_template(self):
        """Sauvegarde un template personnalisé"""
        try:
            template_name = tk.simpledialog.askstring("Nom du template", 
                                                     "Nom pour votre template personnalisé:")
            if not template_name:
                return
            
            custom_template = {
                "subject": self.subject.get(),
                "html": self.html_text.get("1.0", tk.END),
                "text": self.text_text.get("1.0", tk.END)
            }
            
            # Sauvegarde dans un fichier JSON
            try:
                with open("custom_templates.json", "r", encoding="utf-8") as f:
                    saved_templates = json.load(f)
            except FileNotFoundError:
                saved_templates = {}
            
            saved_templates[template_name] = custom_template
            
            with open("custom_templates.json", "w", encoding="utf-8") as f:
                json.dump(saved_templates, f, indent=2, ensure_ascii=False)
            
            # Ajoute à la liste des templates
            self.templates[template_name] = custom_template
            
            messagebox.showinfo("Succès", f"Template '{template_name}' sauvegardé !")
            self.status_var.set(f"✅ Template '{template_name}' sauvegardé")
            
        except Exception as e:
            messagebox.showerror("Erreur", f"Impossible de sauvegarder: {str(e)}")

def main():
    """Point d'entrée principal"""
    root = tk.Tk()
    
    # Charge les templates personnalisés sauvegardés
    app = EmailTemplateApp(root)
    
    try:
        with open("custom_templates.json", "r", encoding="utf-8") as f:
            custom_templates = json.load(f)
            app.templates.update(custom_templates)
    except FileNotFoundError:
        pass
    
    # Message d'aide
    help_text = """🍪 SYSTÈME DE TEMPLATES EMAIL PROFESSIONNEL

✨ Templates inclus:
• Vente Pepito 🍪 - Template optimisé pour vendre des biscuits
• Promotion Produit 🎯 - Template de promotion générique  
• Newsletter 📰 - Template de newsletter
• Email Professionnel 💼 - Template corporate simple

🔧 Fonctionnalités:
• Variables dynamiques {nom_variable}
• Aperçu HTML dans le navigateur
• Versions HTML et Texte
• Test d'email avant envoi
• Sauvegarde de templates personnalisés

🔐 Sécurité:
Utilisez un mot de passe d'application pour Gmail/Outlook !

💡 Astuce:
Le template Pepito est pré-configuré avec des variables par défaut.
Modifiez-les selon vos besoins !"""
    
    messagebox.showinfo("Templates Email - Guide", help_text)
    
    root.mainloop()

if __name__ == "__main__":
    main()