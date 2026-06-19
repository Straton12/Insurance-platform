from django import template
# myapp/templatetags/custom_filters.py
from django import template
import json
import logging
from django.utils import timezone


register = template.Library()

@register.filter
def get_item(dictionary, key):
    """Template filter to access dictionary items by key"""
    return dictionary.get(key)

@register.filter
def multiply(value, arg):
    """Multiply the value by the arg"""
    try:
        return float(value) * float(arg)
    except (ValueError, TypeError):
        return 0

@register.filter
def abs_val(value):
    """Return the absolute value"""
    try:
        return abs(float(value))
    except (ValueError, TypeError):
        return 0
    
@register.filter(name="abs")
def abs_val(value):
    try:
        return abs(float(value))
    except (ValueError, TypeError):
        return 0
@register.filter
def isin(value, arg):
    """Check if value (uppercased) is in a comma-separated list of options"""
    if not value:
        return False
    options = [a.strip().upper() for a in arg.split(',')]
    return value.upper() in options


@register.filter
def in_list(value, arg):
    """
    Check if a value is in a comma-separated list.
    Usage: {{ value|in_list:"A,B,C" }}
    """
    if value is None:
        return False
    return str(value).upper() in [x.strip().upper() for x in arg.split(',')]


@register.filter
def dictsum(dict_values, key):
    """
    Sum up a specific key inside a dict of dicts.
    Example: columns.values|dictsum:"null_count"
    """
    return sum(d.get(key, 0) for d in dict_values if isinstance(d, dict))

@register.filter
def absval(value):
    try:
        return abs(float(value))
    except Exception:
        return value
    
@register.filter
def to_matrix(value):
    """
    Convert a dict-of-dicts (correlation matrix) into a list of lists
    for Chart.js.
    """
    if not isinstance(value, dict):
        return []
    keys = list(value.keys())
    matrix = []
    for k in keys:
        row = [value[k].get(inner, 0) for inner in keys]
        matrix.append(row)
    return matrix

@register.filter
def get_keys(value):
    """Return the keys of a dictionary as a list"""
    if isinstance(value, dict):
        return list(value.keys())
    return []



@register.filter
def multiply(value, arg):
    """Multiply the value by the argument"""
    try:
        return float(value) * float(arg)
    except (ValueError, TypeError):
        return 0

@register.filter
def div(value, arg):
    try:
        return float(value) / float(arg) if arg else 0
    except (ValueError, ZeroDivisionError):
        return 0

@register.filter
def mul(value, arg):
    try:
        return float(value) * float(arg)
    except ValueError:
        return 0
    
@register.filter
def get_item(dictionary, key):
    """Get item from dict safely in templates."""
    if dictionary and key in dictionary:
        return dictionary.get(key)
    return None

@register.filter
def get_item(dictionary, key):
    return dictionary.get(key, [])



@register.filter
def get_item(dictionary, key):
    """Get a value from a dictionary using a key"""
    return dictionary.get(key) if dictionary else None

@register.filter
def zip(lists, other_list):
    """Zip two lists together"""
    return zip(lists, other_list)


@register.filter
def replace(value, arg):
    """
    Replaces characters in a string
    Usage: {{ value|replace:"old,new" }}
    """
    if not value or not arg:
        return value
    
    try:
        old, new = arg.split(',')
        return value.replace(old, new)
    except (ValueError, AttributeError):
        return value



@register.filter
def get_item(dictionary, key):
    """
    Gets an item from a dictionary using a variable as key
    """
    if isinstance(dictionary, dict):
        return dictionary.get(key, '')
    return ''


@register.filter
def split(value, delimiter):
    """Split a string by delimiter"""
    if value:
        return value.split(delimiter)
    return []

@register.filter
def replace(value, args):
    """Replace characters in string"""
    if not value:
        return value
    old, new = args.split(',')
    return value.replace(old, new)

@register.filter
def replace(value, arg):
    """Replace characters in string"""
    old, new = arg.split(',')
    return value.replace(old, new)

@register.filter
def multiply(value, arg):
    """Multiply value by argument"""
    return float(value) * float(arg)


@register.filter
def subtract(value, arg):
    try:
        return float(value) - float(arg)
    except:
        return 0
    
@register.filter
def divide(value, arg):
    try:
        return float(value) / float(arg) if arg != 0 else 0
    except (ValueError, ZeroDivisionError):
        return 0

@register.filter
def multiply(value, arg):
    try:
        return float(value) * float(arg)
    except ValueError:
        return 0
    
@register.filter
def replace(value, args):
    """Template filter to replace substrings safely."""
    if not args:
        return value

    parts = args.split(',')

    # If only old value is provided, replace with empty string
    if len(parts) == 1:
        old = parts[0].strip()
        new = ''
    else:
        old = parts[0].strip()
        new = parts[1].strip()

    try:
        return value.replace(old, new)
    except Exception:
        return value

@register.filter
def multiply(value, arg):
    """Multiply the value by arg"""
    try:
        return float(value) * float(arg)
    except (ValueError, TypeError):
        return 0

@register.filter
def divide(value, arg):
    """Divide the value by arg"""
    try:
        return float(value) / float(arg)
    except (ValueError, TypeError, ZeroDivisionError):
        return 0

@register.filter
def subtract(value, arg):
    """Subtract arg from value"""
    try:
        return float(value) - float(arg)
    except (ValueError, TypeError):
        return 0

@register.filter
def split(value, delimiter):
    """Split string by delimiter"""
    if value:
        return value.split(delimiter)
    return []





@register.filter
def multiply(value, arg):
    try:
        return float(value) * float(arg)
    except:
        return 0

@register.filter
def divide(value, arg):
    try:
        return float(value) / float(arg)
    except:
        return 0

@register.filter
def subtract(value, arg):
    try:
        return float(value) - float(arg)
    except:
        return value

@register.filter
def split(value, arg):
    return value.split(arg)

@register.filter
def replace(value, arg):
    old, new = arg.split(',')
    return value.replace(old, new)


@register.filter
def filter_by_severity(items, severity):
    """
    Filter a list of dictionaries by 'severity' field.
    Usage: fraud_reasons_detailed|filter_by_severity:"critical"
    """
    if not items:
        return []

    severity = str(severity).lower()

    filtered = []
    for item in items:
        try:
            if str(item.get("severity", "")).lower() == severity:
                filtered.append(item)
        except Exception:
            pass

    return filtered







@register.filter
def get_fraud_reasons_detailed(claim):
    """Get detailed fraud reasons for template display"""
    detailed_reasons = []
    
    try:
        # Check if the claim has fraud_reasons stored
        fraud_reasons = getattr(claim, 'fraud_reasons', '')
        
        if fraud_reasons and fraud_reasons != 'No specific indicators':
            # Split by the pipe separator used in your detection system
            reasons_list = fraud_reasons.split(' | ')
            
            for reason in reasons_list:
                if ': ' in reason:
                    rule_part, details_part = reason.split(': ', 1)
                    
                    # Determine severity based on rule type
                    severity = 'medium'
                    rule_lower = rule_part.lower()
                    
                    if 'high amount' in rule_lower or 'critical' in details_part.lower():
                        severity = 'critical'
                    elif 'unusual quantity' in rule_lower or 'frequent provider' in rule_lower:
                        severity = 'high'
                    elif 'repeated' in rule_lower or 'duplicate' in rule_lower:
                        severity = 'medium'
                    elif 'weekend' in rule_lower or 'multiple' in rule_lower:
                        severity = 'low'
                    
                    detailed_reasons.append({
                        'rule': rule_part,
                        'text': details_part,
                        'severity': severity
                    })
        
        # If no reasons from fraud_reasons field, generate based on score
        if not detailed_reasons:
            score = getattr(claim, 'fraud_score', 0)
            if score >= 0.8:
                severity = 'critical'
                text = f"Very high fraud probability score: {score:.3f}"
            elif score >= 0.6:
                severity = 'high'
                text = f"High fraud probability score: {score:.3f}"
            elif score >= 0.3:
                severity = 'medium'
                text = f"Moderate fraud probability score: {score:.3f}"
            elif score > 0:
                severity = 'low'
                text = f"Low fraud probability score: {score:.3f}"
            
            if score > 0:
                detailed_reasons.append({
                    'rule': 'Score-Based Detection',
                    'text': text,
                    'severity': severity
                })
    
    except Exception as e:
        logger.error(f"Error generating detailed fraud reasons: {str(e)}")
        detailed_reasons.append({
            'rule': 'Error',
            'text': 'Error analyzing fraud detection reasons',
            'severity': 'medium'
        })
    
    return detailed_reasons

@register.filter
def get_audit_trail(claim):
    """Generate audit trail data for template"""
    audit_trail = []
    
    # Claim creation
    claim_creation_date = getattr(claim, 'created_at', None)
    if not claim_creation_date:
        claim_creation_date = getattr(claim, 'claim_prov_date', timezone.now())
    
    if claim_creation_date:
        audit_trail.append({
            'action': 'claim_created',
            'user': 'System',
            'timestamp': claim_creation_date,
            'notes': 'Claim was submitted to the system'
        })
    
    # Fraud detection
    if getattr(claim, 'fraud_score', None):
        audit_trail.append({
            'action': 'fraud_detected',
            'user': 'AI System',
            'timestamp': timezone.now(),
            'notes': f'Fraud detection score: {float(claim.fraud_score):.3f}'
        })
    
    # Reviews
    if getattr(claim, 'reviewed_at', None) and getattr(claim, 'reviewed_by', None):
        audit_trail.append({
            'action': 'claim_reviewed',
            'user': claim.reviewed_by.get_full_name() or claim.reviewed_by.username,
            'timestamp': claim.reviewed_at,
            'notes': f'Marked as {"FRAUD" if getattr(claim, "fraud_flag", False) else "NOT FRAUD"}'
        })
    
    # Sort by timestamp
    audit_trail.sort(key=lambda x: x['timestamp'] if x['timestamp'] else timezone.now(), reverse=True)
    
    return audit_trail